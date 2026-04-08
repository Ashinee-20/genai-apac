from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from backend.config import get_settings

try:
    from google.cloud import firestore
except ImportError:  # pragma: no cover
    firestore = None


class FirestoreStore:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.mock_db: dict[str, list[dict[str, Any]]] = {
            self.settings.firestore_tasks_collection: [],
            self.settings.firestore_notes_collection: [],
            self.settings.firestore_papers_collection: [],
            self.settings.firestore_schedules_collection: [],
        }
        self.client = None
        if self.settings.app_mode == "google" and firestore is not None:
            self.client = firestore.Client(project=self.settings.google_cloud_project)

    def save(self, collection: str, payload: dict[str, Any]) -> dict[str, Any]:
        document = {
            **payload,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        if self.client is None:
            self.mock_db.setdefault(collection, []).append(document)
            return document

        self.client.collection(collection).add(document)
        return document

