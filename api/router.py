from fastapi import APIRouter

from modules.student.router import router as student_router

api_router = APIRouter()

api_router.include_router(student_router)
