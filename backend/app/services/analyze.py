import asyncio
import hashlib
from collections import Counter
from time import perf_counter

from app.providers.base import AnalysisProvider
from app.providers.prompt import PROMPT_VERSION
from app.schemas import AnalyzeRequest, AnalyzeResponse, Insight
from app.services.insight_model import MODEL_VERSION, ModelPrediction
from app.services.preprocess import deduplicate
from app.services.priority import score_priority
from app.services.summary import summarize_themes


async def analyze_batch(
    request: AnalyzeRequest,
    provider: AnalysisProvider,
) -> AnalyzeResponse:
    started = perf_counter()
    items, duplicate_count = deduplicate(request.items)
    predictions = await asyncio.gather(*(provider.analyze(item.text) for item in items))
    theme_counts = Counter(prediction.theme for prediction in predictions)

    insights = [
        _to_insight(item.text, item.source, prediction, theme_counts, len(items))
        for item, prediction in zip(items, predictions, strict=True)
    ]
    insights.sort(key=lambda item: item.priority_score, reverse=True)
    latency_ms = round((perf_counter() - started) * 1_000, 2)

    return AnalyzeResponse(
        insights=insights,
        themes=summarize_themes(insights),
        processed_count=len(items),
        duplicate_count=duplicate_count,
        model_version=MODEL_VERSION,
        prompt_version=PROMPT_VERSION,
        latency_ms=latency_ms,
    )


def _to_insight(
    text: str,
    source: str,
    prediction: ModelPrediction,
    theme_counts: Counter[str],
    total_items: int,
) -> Insight:
    priority, breakdown = score_priority(
        urgency=prediction.urgency,
        sentiment=prediction.sentiment,
        theme=prediction.theme,
        confidence=prediction.confidence,
        theme_counts=theme_counts,
        total_items=total_items,
    )
    identifier = hashlib.sha256(f"{source}:{text}".encode()).hexdigest()[:12]
    return Insight(
        id=identifier,
        text=text,
        source=source,
        theme=prediction.theme,
        sentiment=prediction.sentiment,
        urgency=prediction.urgency,
        confidence=prediction.confidence,
        priority_score=priority,
        priority_breakdown=breakdown,
        rationale=prediction.rationale,
    )

