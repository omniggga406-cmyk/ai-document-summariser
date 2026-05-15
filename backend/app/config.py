from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App
    APP_NAME: str = "AI Document Summarizer"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"
    
    # Database
    DATABASE_URL: str
    DATABASE_ECHO: bool = False
    
    # Redis
    REDIS_URL: str
    REDIS_CACHE_TTL: int = 86400  # 24 hours
    
    # Security
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION: int = 3600
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    
    # AI/LLM
    OPENAI_API_KEY: str
    AI_MODEL: str = "gpt-4-turbo"
    AI_TEMPERATURE: float = 0.5
    AI_MAX_TOKENS: int = 2000
    
    # File Upload
    MAX_FILE_SIZE: int = 52428800  # 50MB
    MAX_UPLOAD_FILES: int = 5
    UPLOAD_DIRECTORY: str = "./uploads"
    ALLOWED_EXTENSIONS: str = "pdf,docx,pptx,txt"
    
    # Rate Limiting
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
