from fastapi import FastAPI

from SS18_API.BTTH.routers.students_router import router_students
from SS18_API.BTTH.routers.enrollments_router import router_enrollments


app = FastAPI()


app.include_router(router_students)
app.include_router(router_enrollments)


@app.get("/")
def home():
    return {
        "message": "API dang chay"
    }