from fastapi import APIRouter, Depends, Query

from app import schemas
from app.dependencies import require_active_counsellor
from app.models import User
from app.schemas.enums import SessionRequestStatus

router = APIRouter(prefix="/counsellor", tags=["Counsellor Sessions"])


@router.get("/session-requests", response_model=schemas.SessionRequestCounsellorListResponse)
def list_counsellor_session_requests(
    status: SessionRequestStatus | None = None,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/session-requests/{request_id}", response_model=schemas.SessionRequestDetail)
def get_counsellor_session_request(
    request_id: int,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError


@router.post(
    "/session-requests/{request_id}/accept",
    response_model=schemas.SessionRequestActionResponse,
)
def accept_session_request(
    request_id: int,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError


@router.post(
    "/session-requests/{request_id}/reject",
    response_model=schemas.SessionRequestActionResponse,
)
def reject_session_request(
    request_id: int,
    payload: schemas.SessionRequestReject,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError


@router.patch("/me/availability-status", response_model=schemas.AvailabilityStatusResponse)
def update_availability_status(
    payload: schemas.AvailabilityStatusUpdate,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/me/sessions/upcoming", response_model=schemas.CounsellorUpcomingSessionsResponse)
def get_upcoming_sessions(_: User = Depends(require_active_counsellor)):
    # TODO: implement
    raise NotImplementedError
