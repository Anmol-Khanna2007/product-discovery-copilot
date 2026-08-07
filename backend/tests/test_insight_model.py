from app.services.insight_model import LocalInsightModel


def test_detects_high_urgency_reliability_issue() -> None:
    prediction = LocalInsightModel().predict(
        "The app keeps crashing and this critical bug has blocked our team."
    )

    assert prediction.theme == "reliability"
    assert prediction.sentiment == "negative"
    assert prediction.urgency == "high"
    assert prediction.confidence >= 0.7


def test_uses_general_theme_when_no_keywords_match() -> None:
    prediction = LocalInsightModel().predict("I would like another option on this page.")

    assert prediction.theme == "general"
    assert 0 <= prediction.confidence <= 1


def test_positive_language_is_not_treated_as_urgent() -> None:
    prediction = LocalInsightModel().predict(
        "The setup was easy and the tutorial was helpful."
    )

    assert prediction.theme == "onboarding"
    assert prediction.sentiment == "positive"
    assert prediction.urgency == "low"
