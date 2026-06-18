import json

import httpx

from app.config import Settings
from app.providers.prompt import SYSTEM_PROMPT, build_user_prompt
from app.schemas import Sentiment, Urgency
from app.services.insight_model import ModelPrediction


class OpenAICompatibleProvider:
    """Minimal adapter for APIs implementing the chat-completions contract."""

    name = "openai-compatible"

    def __init__(self, settings: Settings) -> None:
        if not settings.llm_api_key:
            raise ValueError("COPILOT_LLM_API_KEY is required for the hosted provider")
        self.url = f"{settings.llm_base_url.rstrip('/')}/chat/completions"
        self.api_key = settings.llm_api_key
        self.model = settings.llm_model
        self.timeout = settings.request_timeout_seconds

    async def analyze(self, text: str) -> ModelPrediction:
        payload = {
            "model": self.model,
            "temperature": 0,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": build_user_prompt(text)},
            ],
        }
        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(self.url, headers=headers, json=payload)
            response.raise_for_status()

        content = response.json()["choices"][0]["message"]["content"]
        result = json.loads(content)
        return ModelPrediction(
            theme=str(result["theme"]).strip().lower(),
            sentiment=self._sentiment(result["sentiment"]),
            urgency=self._urgency(result["urgency"]),
            confidence=max(0.0, min(1.0, float(result["confidence"]))),
            rationale=str(result["rationale"]).strip(),
        )

    @staticmethod
    def _sentiment(value: str) -> Sentiment:
        if value not in {"positive", "neutral", "negative"}:
            raise ValueError("provider returned an unsupported sentiment")
        return value  # type: ignore[return-value]

    @staticmethod
    def _urgency(value: str) -> Urgency:
        if value not in {"low", "medium", "high"}:
            raise ValueError("provider returned an unsupported urgency")
        return value  # type: ignore[return-value]

