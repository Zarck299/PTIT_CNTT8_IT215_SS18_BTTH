from src.database.database import Base

from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship


class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer,ForeignKey("students.id"))
    course_id = Column(Integer,ForeignKey("courses.id"))
    student = relationship("Student",back_populates="enrollments")
    course = relationship("Course",back_populates="enrollments")