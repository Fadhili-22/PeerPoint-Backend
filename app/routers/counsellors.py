from fastapi import APIRouter, Depends, Query

from app import schemas
from app.dependencies import require_student
from app.models import User
from app.schemas.enums import AvailabilityStatus

router = APIRouter(prefix="/counsellors", tags=["Counsellors"])


@router.get("", response_model=schemas.CounsellorListResponse)
def list_counsellors(
    search: str | None = None,
    availability: AvailabilityStatus | None = None,
    specialties: list[str] | None = Query(default=None),
    language: str | None = None,
    year: int | None = Query(default=None, ge=2, le=4),
    _: User = Depends(require_student),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/{counsellor_id}", response_model=schemas.CounsellorProfileDetail)
def get_counsellor(
    counsellor_id: int,
    _: User = Depends(require_student),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/{counsellor_id}/availability", response_model=schemas.CounsellorAvailabilityResponse)
def get_counsellor_availability(
    counsellor_id: int,
    _: User = Depends(require_student),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/{counsellor_id}/slots", response_model=schemas.CounsellorSlotsResponse)
def get_counsellor_slots(
    counsellor_id: int,
    date: str = Query(..., pattern=r"^\d{4}-\d{2}-\d{2}$"),
    _: User = Depends(require_student),
):
    # TODO: implement
    raise NotImplementedError
