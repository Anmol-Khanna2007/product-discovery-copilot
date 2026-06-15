from app.services.insight_model import LocalInsightModel, ModelPrediction


class LocalProvider:
    name = "local"

    def __init__(self) -> None:
        self.model = LocalInsightModel()

    async def analyze(self, text: str) -> ModelPrediction:
        return self.model.predict(text)

