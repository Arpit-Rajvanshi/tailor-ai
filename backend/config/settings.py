import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    app_name: str = "TailorTalk AI"
    environment: str = "development"
    log_level: str = "info"
    
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    
    api_base_url: str = "http://localhost:8000"
    
    gemini_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    
    google_application_credentials: Optional[str] = "credentials.json"
    drive_shared_folder_id: Optional[str] = None

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
