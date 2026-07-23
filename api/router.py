from fastapi import APIRouter

from modules.student.router import router as student_router
from modules.auth.router import router as auth_router
from modules.tenant.router import router as tenant_router
from modules.teacher.router import router as teacher_router

api_router = APIRouter()

api_router.include_router(student_router)
api_router.include_router(auth_router)
api_router.include_router(tenant_router)
api_router.include_router(teacher_router)