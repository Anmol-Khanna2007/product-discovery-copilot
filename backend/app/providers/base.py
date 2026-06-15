from typing import Protocol

from app.services.insight_model import ModelPrediction


class AnalysisProvider(Protocol):
    name: str

    async def analyze(self, text: str) -> ModelPrediction:
        """Analyze one normalized feedback statement."""
        ...

