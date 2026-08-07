from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Product Discovery Copilot API"
    environment: str = "development"
    api_prefix: str = "/api/v1"
    allowed_origins: str = "http://localhost:5173"
    provider: str = "local"
    llm_base_url: str = "https://api.openai.com/v1"
    llm_api_key: str = ""
    llm_model: str = "gpt-4.1-mini"
    request_timeout_seconds: float = 20.0

    model_config = SettingsConfigDict(env_file=".env", env_prefix="COPILOT_")

    @property
    def origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.allowed_origins.split(",")
            if origin.strip()
        ]


@lru_cache
def get_settings() -> Settings:
    return Settings()
