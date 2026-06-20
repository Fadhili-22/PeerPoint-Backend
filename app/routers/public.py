from fastapi import APIRouter, Query

from app import schemas
from app.schemas.enums import AvailabilityStatus

router = APIRouter(prefix="/public", tags=["Public"])


@router.get("/counsellors/featured", response_model=schemas.FeaturedCounsellorsResponse)
def get_featured_counsellors(
    status: AvailabilityStatus | None = Query(default=AvailabilityStatus.available),
    limit: int = Query(default=12, ge=1, le=50),
):
    # TODO: implement
    raise NotImplementedError


@router.get("/stats", response_model=schemas.PublicStatsResponse)
def get_public_stats():
    # TODO: implement
    raise NotImplementedError
