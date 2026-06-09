from collections import Counter

from app.schemas import PriorityBreakdown, Sentiment, Urgency

URGENCY_VALUE: dict[Urgency, float] = {"low": 0.25, "medium": 0.65, "high": 1.0}
SENTIMENT_VALUE: dict[Sentiment, float] = {
    "positive": 0.05,
    "neutral": 0.35,
    "negative": 1.0,
}


def score_priority(
    *,
    urgency: Urgency,
    sentiment: Sentiment,
    theme: str,
    confidence: float,
    theme_counts: Counter[str],
    total_items: int,
) -> tuple[float, PriorityBreakdown]:
    """Calculate a transparent 0-100 score from four normalized signals."""
    frequency = theme_counts[theme] / max(1, total_items)
    breakdown = PriorityBreakdown(
        urgency=URGENCY_VALUE[urgency],
        negative_sentiment=SENTIMENT_VALUE[sentiment],
        frequency=round(frequency, 3),
        confidence=confidence,
    )
    weighted = (
        0.35 * breakdown.urgency
        + 0.30 * breakdown.negative_sentiment
        + 0.20 * breakdown.frequency
        + 0.15 * breakdown.confidence
    )
    return round(weighted * 100, 1), breakdown

