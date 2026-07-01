from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analysis_returns_ranked_explainable_results() -> None:
    response = client.post(
        "/api/v1/analyze",
        json={
            "items": [
                {"text": "The app crashes and blocks my work.", "source": "survey"},
                {"text": "Calendar integration would be useful.", "source": "interview"},
            ]
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert body["processed_count"] == 2
    assert len(body["themes"]) == 2
    assert body["insights"][0]["priority_score"] >= body["insights"][1]["priority_score"]
    assert "priority_breakdown" in body["insights"][0]


def test_analysis_deduplicates_equivalent_items() -> None:
    response = client.post(
        "/api/v1/analyze",
        json={
            "items": [
                {"text": "The page is slow!"},
                {"text": "the page is slow"},
            ]
        },
    )

    assert response.status_code == 200
    assert response.json()["processed_count"] == 1
    assert response.json()["duplicate_count"] == 1

