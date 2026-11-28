from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class Settings(BaseSettings):
    """
    Global application settings.
    Loaded from environment variables and .env files.
    """
    openai_key:str = Field(..., alias="OPENAI_API_KEY")
    anthropic_key:str = Field(..., alias="ANTHROPIC_API_KEY")
    llm_provider:str = Field(..., alias="LLM_PROVIDER")
    llm_fallback_provider:str = Field(..., alias="LLM_FALLBACK_PROVIDER")
    simulate_openai_failure:bool = Field(..., alias="SIMULATE_OPENAI_FAILURE")

    llm_max_retries: int = Field(
        default=2,
        ge=0,
    )
    llm_retry_delay: float = Field(
        default=1,
        ge=0,
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
        env_file_encoding="utf-8"
    )

@lru_cache
def get_settings() -> Settings:
    """
    Cached settings instance.
    Ensures settings are loaded only once.
    """
    return Settings()

settings = get_settings()