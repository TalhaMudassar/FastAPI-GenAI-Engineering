from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from functools import lru_cache

class Settings(BaseSettings):
    """
    Global application settings.
    Loaded from environment variables and .env files.
    """
    openai_key:str = Field(..., alias="OPENAI_API_KEY")
    # db_name:str = Field(..., alias="DB_NAME")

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