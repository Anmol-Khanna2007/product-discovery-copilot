from app.config import Settings
from app.providers.base import AnalysisProvider
from app.providers.local import LocalProvider
from app.providers.openai_compatible import OpenAICompatibleProvider


def create_provider(settings: Settings) -> AnalysisProvider:
    if settings.provider == "local":
        return LocalProvider()
    if settings.provider == "openai-compatible":
        return OpenAICompatibleProvider(settings)
    raise ValueError(f"Unsupported provider: {settings.provider}")

