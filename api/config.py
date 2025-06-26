# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "My Awesome Search API"
    AWS_REGION: str
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    S3_BUCKET_NAME: str
    BATCH_JOB_QUEUE: str
    BATCH_JOB_DEFINITION: str
    QDRANT_URL: str
    QDRANT_API_KEY: str
    EMBEDDING_MODEL_NAME: str = "jinaai/jina-clip-v2-base-en"

    class Config:
        env_file = ".env"

settings = Settings()
