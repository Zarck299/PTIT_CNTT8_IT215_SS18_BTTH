from fastapi import HTTPException

from SS18_API.BTTH.models.students_model import Student


def get_student_detail(student_id, db):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sinh viên"
        )

    courses = []

    for enrollment in student.enrollments:
        courses.append({
            "id": enrollment.course.id,
            "name": enrollment.course.name,
            "status": enrollment.course.status
        })

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,

        "department": {
            "id": student.department.id,
            "name": student.department.name
        },

        "courses": courses
    }