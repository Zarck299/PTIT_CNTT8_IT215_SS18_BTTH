from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from BTTH.database.database import get_db
from SS18_API.BTTH.schemas.enrollments_schema import EnrollmentCreate
from SS18_API.BTTH.services.enrollments_service import add_enrollment


router_enrollments = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)


@router_enrollments.post(
    "",
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return add_enrollment(enrollment, db)