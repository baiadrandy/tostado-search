"""
Configuration settings for Flynn's Device Management Search Backend
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # API Settings
    API_TITLE: str = "Flynn's Device Management Search API"
    API_VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"
    
    # Server Settings
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    MOCK_MODE: bool = os.getenv("MOCK_MODE", "true").lower() == "true"
    
    # CORS Settings
    CORS_ORIGINS: list = ["*"]  # Configure based on gateway
    
    # JWT Settings (Optional - for discovery phase)
    JWT_VALIDATION_ENABLED: bool = os.getenv("JWT_VALIDATION_ENABLED", "false").lower() == "true"
    OIDC_JWKS_URI: Optional[str] = os.getenv("OIDC_JWKS_URI", None)
    EXPECTED_ISSUER: Optional[str] = os.getenv("EXPECTED_ISSUER", None)
    EXPECTED_AUDIENCE: Optional[str] = os.getenv("EXPECTED_AUDIENCE", None)
    
    # External API Settings
    JIRA_API_URL: str = os.getenv("JIRA_API_URL", "")
    JIRA_API_KEY: str = os.getenv("JIRA_API_KEY", "")
    JIRA_TIMEOUT: int = int(os.getenv("JIRA_TIMEOUT", "4"))
    
    AIRTABLE_API_URL: str = os.getenv("AIRTABLE_API_URL", "")
    AIRTABLE_API_KEY: str = os.getenv("AIRTABLE_API_KEY", "")
    AIRTABLE_BASE_ID: str = os.getenv("AIRTABLE_BASE_ID", "")
    AIRTABLE_TIMEOUT: int = int(os.getenv("AIRTABLE_TIMEOUT", "4"))
    
    # Logging Settings
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
