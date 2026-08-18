from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = Field(default='Scrape')
    app_env: str = Field(default='development')
    database_url: str = Field(default='postgresql://postgres:postgres@localhost:5432/scrape')
    redis_url: str = Field(default='redis://localhost:6379/0')
    secret_key: str = Field(default='change-me')
    max_upload_size_mb: int = Field(default=50)
    feature_version: str = Field(default='v1.0')

    class Config:
        env_file = '.env'


@lru_cache
def get_settings() -> Settings:
    return Settings()
