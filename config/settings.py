from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # LLM
    llm_provider: str = "nvidia"
    llm_model: str = "nvidia/nemotron-3.5-lightning-30b-a3b"
    llm_api_key: str = Field(...)
    llm_base_url: str = "https://integrate.api.nvidia.com/v1"

    # Budgets
    max_tokens_per_task: int = 50000
    max_time_per_task_seconds: int = 600

    # Postgres
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_db: str = "cdc_project2"
    postgres_user: str = "cdc"
    postgres_password: str = "change-me"

    # Redis
    redis_host: str = "localhost"
    redis_port: int = 6379
    redis_password: str = "change-me"

    # Langfuse
    langfuse_host: str = "http://localhost:3000"
    langfuse_public_key: str = "pk-..."
    langfuse_secret_key: str = "sk-..."

    # App
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
