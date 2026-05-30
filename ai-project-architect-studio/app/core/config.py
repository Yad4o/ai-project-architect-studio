from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Project Architect Studio"
    app_env: str = "development"
    app_debug: bool = True
    database_url: str = "sqlite:///./dev.db"
    ai_provider: str = "demo"
    openai_api_key: str | None = Field(default=None, repr=False)
    openai_model: str = "gpt-4.1-mini"
    secret_key: str = Field(default="change-this-in-production", repr=False)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def project_root(self) -> Path:
        return Path(__file__).resolve().parents[2]

    @property
    def export_dir(self) -> Path:
        return self.project_root / "exports"


@lru_cache
def get_settings() -> Settings:
    return Settings()

