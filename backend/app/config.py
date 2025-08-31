import os
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # points to backend/app

class Settings(BaseSettings):
    FIREBASE_API_KEY: str
    FIREBASE_AUTH_DOMAIN: str
    FIREBASE_PROJECT_ID: str
    FIREBASE_STORAGE_BUCKET: str
    FIREBASE_MESSAGING_SENDER_ID: str
    FIREBASE_APP_ID: str
    FIREBASE_MEASUREMENT_ID: str

    model_config = SettingsConfigDict(
        env_file=os.path.join(BASE_DIR, ".env"),  # explicitly load backend/app/.env
        env_file_encoding="utf-8",
        case_sensitive=True
    )

settings = Settings()
