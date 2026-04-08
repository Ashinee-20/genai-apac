from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone

from backend.config import get_settings
from backend.models.workflow import ScheduleItem
from backend.services.firestore_store import FirestoreStore

try:
    import google.auth
    from googleapiclient.discovery import build
    from google.oauth2 import service_account
except ImportError:  # pragma: no cover
    google = None
    build = None
    service_account = None


class CalendarService:
    def __init__(self, store: FirestoreStore) -> None:
        self.settings = get_settings()
        self.store = store
        self.client = None

        if self.settings.app_mode == "google" and build is not None:
            credentials = None
            credentials_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
            if credentials_path and service_account is not None:
                credentials = service_account.Credentials.from_service_account_file(
                    credentials_path,
                    scopes=["https://www.googleapis.com/auth/calendar"],
                )
            else:
                credentials, _ = google.auth.default(
                    scopes=["https://www.googleapis.com/auth/calendar"]
                )

            self.client = build("calendar", "v3", credentials=credentials)

    def schedule_study_block(self, user_id: str, title: str, create_event: bool) -> list[ScheduleItem]:
        start = datetime.now(timezone.utc) + timedelta(days=1)
        end = start + timedelta(minutes=30)
        item = ScheduleItem(
            title=title,
            starts_at=start.isoformat(),
            ends_at=end.isoformat(),
            provider="google-calendar" if self.client and create_event else "mock",
            created=False,
        )

        if self.client and create_event:
            event = {
                "summary": item.title,
                "start": {"dateTime": item.starts_at},
                "end": {"dateTime": item.ends_at},
            }
            created_event = self.client.events().insert(
                calendarId=self.settings.google_calendar_id,
                body=event,
            ).execute()
            item = ScheduleItem(
                title=item.title,
                starts_at=item.starts_at,
                ends_at=item.ends_at,
                provider="google-calendar",
                created=True,
                event_id=created_event.get("id"),
                event_link=created_event.get("htmlLink"),
            )

        self.store.save(
            self.settings.firestore_schedules_collection,
            {"user_id": user_id, **item.model_dump()},
        )
        return [item]
