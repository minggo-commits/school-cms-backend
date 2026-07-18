from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from core.database import get_db
from .models import User
from .schemas import UserRegister, UserLogin
from .security import get_password_hash, verify_password, create_access_token
from modules.tenant.repository import TenantRepository

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

@router.post("/register")
def register(payload: UserRegister, x_tenant_id: str = Header(...), db: Session = Depends(get_db)):
    # Pastikan tenant terdaftar aktif
    if not TenantRepository(db).get_by_id(x_tenant_id):
        raise HTTPException(status_code=404, detail="Sekolah/Tenant tidak ditemukan")
        
    if db.query(User).filter(User.tenant_id == x_tenant_id, User.username == payload.username).first():
        raise HTTPException(status_code=400, detail="Username sudah digunakan di sekolah ini")
        
    new_user = User(
        tenant_id=x_tenant_id,
        username=payload.username,
        hashed_password=get_password_hash(payload.password),
        role=payload.role
    )
    db.add(new_user)
    db.commit()
    return {"message": f"Registrasi sukses untuk role {payload.role}"}

@router.post("/login")
def login(payload: UserLogin, x_tenant_id: str = Header(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.tenant_id == x_tenant_id, User.username == payload.username).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Username atau password salah")
        
    # KUNCI UTAMA MULTI-TENANT: Bungkus tenant_id sekolah ke dalam klaim JWT
    token = create_access_token(data={"sub": user.username, "tenant_id": user.tenant_id, "role": user.role})
    return {"access_token": token, "token_type": "bearer", "role": user.role}