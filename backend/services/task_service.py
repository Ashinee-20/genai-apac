from __future__ import annotations

from backend.config import get_settings
from backend.models.workflow import TaskItem
from backend.services.firestore_store import FirestoreStore


class TaskService:
    def __init__(self, store: FirestoreStore) -> None:
        self.settings = get_settings()
        self.store = store

    def create_tasks(self, user_id: str, query: str) -> list[TaskItem]:
        tasks = [
            TaskItem(title=f"Review updates for: {query}", due_hint="today"),
            TaskItem(title="Extract 3 takeaways and 1 follow-up action", due_hint="today"),
            TaskItem(title="Prepare the next reading session", due_hint="tomorrow"),
        ]
        for task in tasks:
            self.store.save(
                self.settings.firestore_tasks_collection,
                {"user_id": user_id, **task.model_dump()},
            )
        return tasks


