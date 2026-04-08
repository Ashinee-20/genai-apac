from __future__ import annotations

from backend.models.workflow import WorkflowRequest, WorkflowResponse
from backend.services.calendar_service import CalendarService
from backend.services.firestore_store import FirestoreStore
from backend.services.notes_service import NotesService
from backend.services.research_service import ResearchService
from backend.services.task_service import TaskService


class WorkflowService:
    def __init__(self) -> None:
        self.store = FirestoreStore()
        self.research = ResearchService()
        self.tasks = TaskService(self.store)
        self.notes = NotesService(self.store)
        self.calendar = CalendarService(self.store)

    def execute(self, request: WorkflowRequest) -> WorkflowResponse:
        trace: list[str] = ["orchestrator: received request"]
        updates = self.research.summarize_latest_updates(request.query)
        trace.append("research_agent: fetched update summaries")
        tasks = self.tasks.create_tasks(request.user_id, request.query)
        trace.append("task_agent: created tasks")
        notes = self.notes.save_notes(request.user_id, updates)
        trace.append("notes_agent: saved notes")

        schedules = []
        if self._should_schedule(request.query):
            schedules = self.calendar.schedule_study_block(
                request.user_id,
                title=f"Reading block for {request.query}",
                create_event=request.create_calendar_event,
            )
            trace.append("scheduler_agent: proposed schedule")
        else:
            trace.append("scheduler_agent: skipped because no scheduling intent was detected")

        return WorkflowResponse(
            query=request.query,
            mode=self.store.settings.app_mode,
            updates=updates,
            tasks=tasks,
            notes=notes,
            schedules=schedules,
            trace=trace,
        )

    def _should_schedule(self, query: str) -> bool:
        lowered = query.lower()
        keywords = [
            "schedule",
            "calendar",
            "remind",
            "reminder",
            "block time",
            "book time",
            "set up time",
            "tomorrow",
            "tonight",
            "next week",
            "time to read",
            "reading block",
            "study block",
        ]
        return any(keyword in lowered for keyword in keywords)
