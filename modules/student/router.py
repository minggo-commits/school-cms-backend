from fastapi import APIRouter, Depends, Header
from sqlalchemy.orm import Session
from core.database import get_db
from .schemas import StudentCreate, StudentResponse
from .repository import StudentRepository
from modules.auth.dependencies import TenantRoleChecker

router = APIRouter(prefix="/api/students", tags=["Students Fitur"])

# Get All Siswa: Hanya admin sekolah atau guru sekolah tersebut yang boleh melihat
@router.get("", response_model=list[StudentResponse])
def get_students(x_tenant_id: str = Header(...), db: Session = Depends(get_db), current_user = Depends(TenantRoleChecker(["admin", "teacher"]))):
    repo = StudentRepository(db, tenant_id=x_tenant_id)
    return repo.get_all()

# Create Profil: Hanya admin sekolah yang boleh eksekusi
@router.post("", response_model=StudentResponse, status_code=201)
def create_profile(payload: StudentCreate, x_tenant_id: str = Header(...), db: Session = Depends(get_db), current_user = Depends(TenantRoleChecker(["admin"]))):
    repo = StudentRepository(db, tenant_id=x_tenant_id)
    return repo.create(user_id=payload.user_id, nisn=payload.nisn, name=payload.name, classroom=payload.classroom)