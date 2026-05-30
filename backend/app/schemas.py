from typing import Literal

from pydantic import BaseModel, Field, field_validator

Sentiment = Literal["positive", "neutral", "negative"]
Urgency = Literal["low", "medium", "high"]


class FeedbackInput(BaseModel):
    text: str = Field(min_length=3, max_length=2_000)
    source: str = Field(default="manual", min_length=1, max_length=50)

    @field_validator("text")
    @classmethod
    def normalize_text(cls, value: str) -> str:
        normalized = " ".join(value.split())
        if len(normalized) < 3:
            raise ValueError("feedback must contain at least three visible characters")
        return normalized


class AnalyzeRequest(BaseModel):
    items: list[FeedbackInput] = Field(min_length=1, max_length=200)


class PriorityBreakdown(BaseModel):
    urgency: float = Field(ge=0, le=1)
    negative_sentiment: float = Field(ge=0, le=1)
    frequency: float = Field(ge=0, le=1)
    confidence: float = Field(ge=0, le=1)


class Insight(BaseModel):
    id: str
    text: str
    source: str
    theme: str
    sentiment: Sentiment
    urgency: Urgency
    confidence: float = Field(ge=0, le=1)
    priority_score: float = Field(ge=0, le=100)
    priority_breakdown: PriorityBreakdown
    rationale: str


class ThemeSummary(BaseModel):
    theme: str
    item_count: int = Field(ge=1)
    average_priority: float = Field(ge=0, le=100)
    recommendation: str


class AnalyzeResponse(BaseModel):
    insights: list[Insight]
    themes: list[ThemeSummary]
    processed_count: int = Field(ge=0)
    duplicate_count: int = Field(ge=0)
    model_version: str
    prompt_version: str
    latency_ms: float = Field(ge=0)


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    environment: str
    model_version: str


class ModelMetadata(BaseModel):
    provider: str
    model_version: str
    prompt_version: str
    supported_themes: list[str]

