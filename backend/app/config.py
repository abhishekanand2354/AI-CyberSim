"""
Application Configuration

Pydantic settings for managing environment variables and application configuration.
"""

from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application
    APP_NAME: str = "AI Cyber Attack Simulation"
    DEBUG: bool = False
    
    # MongoDB
    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = "cyber_sim_db"
    
    # JWT Authentication
    JWT_SECRET_KEY: str = "your-secret-key-change-this-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:5174", "http://localhost:3000"]
    
    # LLM API Configuration
    LLM_PROVIDER: str = "mock"  # Options: openai, gemini, mock
    OPENAI_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    LLM_MODEL: str = "gpt-4"  # or gemini-pro
    LLM_RATE_LIMIT_PER_MINUTE: int = 10
    
    # Reports
    REPORTS_OUTPUT_DIR: str = "./reports_output"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
