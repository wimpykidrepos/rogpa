from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=Path(__file__).resolve().parents[4] / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "Rogpa"
    app_version: str = "1.0.0"
    app_env: Literal["development", "testing", "production"] = "development"

    database_url: str

    api_host: str = "0.0.0.0"
    api_port: int = 8000

    jwt_secret_key: SecretStr | None = None
    jwt_access_token_expire_minutes: int = 30


@lru_cache
def get_settings() -> Settings:
    """Return a cached application settings instance."""
    return Settings()
