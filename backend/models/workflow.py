from typing import Any

from pydantic import BaseModel, Field


class WorkflowRequest(BaseModel):
    user_id: str = Field(default="demo-user")
    query: str
    create_calendar_event: bool = Field(default=False)


class UpdateItem(BaseModel):
    title: str
    source: str
    summary: str
    url: str


class TaskItem(BaseModel):
    title: str
    status: str = "planned"
    due_hint: str | None = None


class ScheduleItem(BaseModel):
    title: str
    starts_at: str
    ends_at: str
    provider: str = "mock"
    created: bool = False
    event_id: str | None = None
    event_link: str | None = None


class WorkflowResponse(BaseModel):
    query: str
    mode: str
    updates: list[UpdateItem]
    tasks: list[TaskItem]
    notes: list[dict[str, Any]]
    schedules: list[ScheduleItem]
    trace: list[str]
