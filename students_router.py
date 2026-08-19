from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from BTTH.database.database import get_db
from SS18_API.BTTH.services.students_service import get_student_detail
router_student = APIRouter(
    prefix= "/students",
    tags= ["Students"]
)

@router_student.get("/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    return get_student_detail(student_id, db)