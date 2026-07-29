from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    OPENAI_API_KEY: str
    API_KEY: str = "nova_secret_token_2026"
    VECTOR_DB_PATH: str = "./chroma_db"
    LOG_LEVEL: str = "INFO"
    MODEL_NAME: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    PROJECT_NAME: str = "NovaCart AI Intelligence"
    API_V1_STR: str = "/api/v1"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
