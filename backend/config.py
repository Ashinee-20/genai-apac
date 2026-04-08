import os
from functools import lru_cache

from dotenv import load_dotenv
from pydantic import BaseModel


load_dotenv()


class Settings(BaseModel):
    app_name: str = os.getenv("APP_NAME", "My AI News Updater")
    app_mode: str = os.getenv("APP_MODE", "mock")
    google_cloud_project: str = os.getenv("GOOGLE_CLOUD_PROJECT", "root-opus-491605-n1")
    google_cloud_location: str = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
    model: str = os.getenv("MODEL", "gemini-2.5-flash")
    fallback_model: str = os.getenv("FALLBACK_MODEL", "gemini-2.0-flash")
    image_model: str = os.getenv("IMAGE_MODEL", "imagen-3.0-generate-002")
    google_calendar_id: str = os.getenv("GOOGLE_CALENDAR_ID", "primary")
    firestore_tasks_collection: str = os.getenv("FIRESTORE_COLLECTION_TASKS", "tasks")
    firestore_notes_collection: str = os.getenv("FIRESTORE_COLLECTION_NOTES", "notes")
    firestore_papers_collection: str = os.getenv("FIRESTORE_COLLECTION_PAPERS", "papers")
    firestore_schedules_collection: str = os.getenv("FIRESTORE_COLLECTION_SCHEDULES", "schedules")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
