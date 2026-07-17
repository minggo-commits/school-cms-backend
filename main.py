from fastapi import FastAPI

from api.router import api_router
from core.exception_handlers import duplicate_student_handler
from modules.student.exceptions import DuplicateStudentException

app = FastAPI(
    title="School CMS API"
)

app.include_router(api_router)
app.add_exception_handler(DuplicateStudentException, duplicate_student_handler)