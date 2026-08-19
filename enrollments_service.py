from fastapi import HTTPException

from BTTH.models.students import Student
from SS18_API.BTTH.models.courses_model import Course
from SS18_API.BTTH.models.enrollments_model import Enrollment


def add_enrollment(enrollment, db):

    student = db.query(Student).filter(
        Student.id == enrollment.student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )
    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Sinh viên không ở trạng thái ACTIVE"
        )
    course = db.query(Course).filter(
        Course.id == enrollment.course_id
    ).first()

    if course is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy khóa học"
        )
    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Khóa học không ở trạng thái OPEN"
        )
    old_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment.student_id,
        Enrollment.course_id == enrollment.course_id
    ).first()

    if old_enrollment is not None:
        raise HTTPException(
            status_code=400,
            detail="Sinh viên đã đăng ký khóa học này"
        )
    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return {
        "message": "Đăng ký khóa học thành công",
        "data": new_enrollment
    }