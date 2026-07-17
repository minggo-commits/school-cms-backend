from fastapi import Request
from fastapi.responses import JSONResponse

from modules.student.exceptions import DuplicateStudentException  

async def duplicate_student_handler(
    request: Request,
    exc: DuplicateStudentException
):

    return JSONResponse(
        status_code=409,
        content={
            "message": "NISN sudah terdaftar."
        }
    )