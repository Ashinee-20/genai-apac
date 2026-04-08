from __future__ import annotations

from backend.config import get_settings
from backend.models.workflow import UpdateItem
from backend.services.firestore_store import FirestoreStore


class NotesService:
    def __init__(self, store: FirestoreStore) -> None:
        self.settings = get_settings()
        self.store = store

    def save_notes(self, user_id: str, updates: list[UpdateItem]) -> list[dict]:
        notes: list[dict] = []
        for update in updates:
            note = {
                "user_id": user_id,
                "title": update.title,
                "content": update.summary,
                "source": update.source,
            }
            saved = self.store.save(self.settings.firestore_notes_collection, note)
            notes.append(saved)
        return notes


