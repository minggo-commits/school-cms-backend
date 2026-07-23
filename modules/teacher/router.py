from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from core.database import get_db
from .schemas import TeacherCreate, TeacherResponse
from .service import TeacherService
from modules.auth.dependencies import TenantRoleChecker

router = APIRouter(prefix="/api/teachers", tags=["Teachers Fitur"])

# Get All Guru: Hanya admin sekolah yang boleh melihat
@router.get("", response_model=list[TeacherResponse])
def get_teachers(x_tenant_id: str = Header(...), db: Session = Depends(get_db), current_user = Depends(TenantRoleChecker(["admin"]))):
    service = TeacherService(db, tenant_id=x_tenant_id)
    return service.get_all_teachers()

# Create Guru: Hanya admin sekolah yang boleh eksekusi
@router.post("", response_model=TeacherResponse, status_code=201)
def create_teacher(payload: TeacherCreate, x_tenant_id: str = Header(...), db: Session = Depends(get_db), current_user = Depends(TenantRoleChecker(["admin"]))):
    service = TeacherService(db, tenant_id=x_tenant_id)
    return service.create_teacher(teacher_id=payload.nip, name=payload.name, subject=payload.subject)

# Delete Guru: Hanya admin sekolah yang boleh eksekusi
@router.delete("/{teacher_id}", status_code=204)
def delete_teacher(teacher_id: str, x_tenant_id: str = Header(...), db: Session = Depends(get_db), current_user = Depends(TenantRoleChecker(["admin"]))):
    service = TeacherService(db, tenant_id=x_tenant_id)
    service.delete_teacher(teacher_id=teacher_id)
    return {"message": "Teacher deleted successfully"}