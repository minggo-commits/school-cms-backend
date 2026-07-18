from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from .schemas import TenantCreate, TenantResponse
from .repository import TenantRepository

router = APIRouter(prefix="/api/tenants", tags=["Tenants (SaaS Admin)"])

@router.post("", response_model=TenantResponse, status_code=201)
def register_new_school(payload: TenantCreate, db: Session = Depends(get_db)):
    repo = TenantRepository(db)
    if repo.get_by_id(payload.id):
        raise HTTPException(status_code=400, detail="ID Sekolah sudah terdaftar")
    return repo.create(tenant_id=payload.id, name=payload.name, plan=payload.plan)