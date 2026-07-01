from collections import Counter

from app.services.priority import score_priority


def test_priority_increases_for_urgent_negative_feedback() -> None:
    high, breakdown = score_priority(
        urgency="high",
        sentiment="negative",
        theme="reliability",
        confidence=0.9,
        theme_counts=Counter({"reliability": 3, "general": 1}),
        total_items=4,
    )
    low, _ = score_priority(
        urgency="low",
        sentiment="positive",
        theme="general",
        confidence=0.9,
        theme_counts=Counter({"reliability": 3, "general": 1}),
        total_items=4,
    )

    assert high > low
    assert breakdown.frequency == 0.75
    assert high <= 100

