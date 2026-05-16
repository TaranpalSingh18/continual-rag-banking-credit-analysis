from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # API
    API_TITLE: str = "Continual RAG Agent - Banking Credit Analysis"
    API_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Groq API
    GROQ_API_KEY: str
    GROQ_MODEL: str = "llama-3.1-8b-instant"
    
    # Database (MongoDB)
    MONGODB_URL: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "continual-rag"
    DATABASE_URL: str = "mongodb://localhost:27017/continual-rag"
    
    # Vector DB Paths
    FAISS_INDEX_PATH: str = "./data/faiss_index"
    ARCHIVE_INDEX_PATH: str = "./data/archive_index"
    METADATA_STORE_PATH: str = "./data/metadata_store"
    
    # Ingestion
    CONFLICT_THRESHOLD: float = 0.75
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    # External APIs
    RBI_API_BASE: str = "https://api.rbi.org.in"
    SEBI_API_BASE: str = "https://api.sebi.gov.in"
    NSE_API_BASE: str = "https://api.nseindia.com"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
