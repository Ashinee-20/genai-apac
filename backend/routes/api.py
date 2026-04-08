from fastapi import APIRouter

from backend.config import get_settings
from backend.models.workflow import WorkflowRequest, WorkflowResponse
from backend.services.workflow_service import WorkflowService


router = APIRouter(prefix="/api", tags=["api"])
service = WorkflowService()


@router.get("/health")
def health() -> dict:
    settings = get_settings()
    return {
        "status": "ok",
        "app": settings.app_name,
        "mode": settings.app_mode,
        "project": settings.google_cloud_project,
    }


@router.post("/workflow", response_model=WorkflowResponse)
def run_workflow(payload: WorkflowRequest) -> WorkflowResponse:
    return service.execute(payload)

