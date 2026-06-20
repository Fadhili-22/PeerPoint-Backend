from fastapi import APIRouter, Depends

from app import schemas
from app.dependencies import require_active_counsellor
from app.models import User

router = APIRouter(prefix="/counsellor/me", tags=["Counsellor Availability"])


@router.get("/availability", response_model=schemas.CounsellorAvailabilityManageResponse)
def get_my_availability(_: User = Depends(require_active_counsellor)):
    # TODO: implement
    raise NotImplementedError


@router.put("/availability", response_model=schemas.CounsellorAvailabilityManageResponse)
def update_my_availability(
    payload: schemas.CounsellorAvailabilityUpdate,
    _: User = Depends(require_active_counsellor),
):
    # TODO: implement
    raise NotImplementedError
