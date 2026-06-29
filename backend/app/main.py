from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.monitoring import metrics
from app.providers.factory import create_provider
from app.providers.prompt import PROMPT_VERSION
from app.schemas import (
    AnalyzeRequest,
    AnalyzeResponse,
    HealthResponse,
    ModelMetadata,
)
from app.services.analyze import analyze_batch
from app.services.insight_model import MODEL_VERSION, LocalInsightModel

settings = get_settings()
provider = create_provider(settings)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Explainable product-feedback analysis for early MVP teams.",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/health", response_model=HealthResponse, tags=["operations"])
async def health() -> HealthResponse:
    return HealthResponse(environment=settings.environment, model_version=MODEL_VERSION)


@app.get(f"{settings.api_prefix}/model", response_model=ModelMetadata, tags=["model"])
async def model_metadata() -> ModelMetadata:
    return ModelMetadata(
        provider=provider.name,
        model_version=MODEL_VERSION,
        prompt_version=PROMPT_VERSION,
        supported_themes=LocalInsightModel.supported_themes,
    )


@app.get(f"{settings.api_prefix}/metrics", tags=["operations"])
async def get_metrics() -> dict[str, int | float]:
    return metrics.snapshot()


@app.post(
    f"{settings.api_prefix}/analyze",
    response_model=AnalyzeResponse,
    tags=["analysis"],
)
async def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    try:
        response = await analyze_batch(request, provider)
    except Exception as exc:
        metrics.record_failure()
        raise HTTPException(
            status_code=502,
            detail="The analysis provider failed. Retry or select the local provider.",
        ) from exc

    metrics.record_success(
        response.processed_count,
        response.duplicate_count,
        response.latency_ms,
    )
    return response

