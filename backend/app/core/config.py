from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    database_url: str = "sqlite:///./financial_intelligence.db"
    frontend_origin: str = "http://localhost:5173"
    openai_api_key: str | None = None
    llm_model: str = "gpt-4.1-mini"
    enable_llm: bool = False
    audit_log_path: str = "logs/audit.jsonl"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
