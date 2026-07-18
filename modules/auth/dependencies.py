from fastapi import Depends, HTTPException, status, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
import jwt

from core.database import get_db
from .models import User
from .security import SECRET_KEY, ALGORITHM

security = HTTPBearer()

class TenantRoleChecker:
    def __init__(self, allowed_roles: list[str]):
        self.allowed_roles = allowed_roles

    def __call__(self, x_tenant_id: str = Header(..., description="ID Tenant Aktif"), credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
        token = credentials.credentials
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            username: str = payload.get("sub")
            token_tenant_id: str = payload.get("tenant_id")
            role: str = payload.get("role")
            
            if not username or not token_tenant_id or not role:
                raise HTTPException(status_code=401, detail="Kredensial token tidak lengkap")
            
            # CEGAH KEBOCORAN ANTAR TENANT: 
            # Pastikan tenant_id di token sama dengan X-Tenant-ID yang di-request di header!
            if token_tenant_id != x_tenant_id:
                raise HTTPException(status_code=403, detail="Akses ilegal lintas sekolah ditolak!")
                
            if role not in self.allowed_roles:
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Role Anda tidak diizinkan")
                
        except jwt.PyJWTError as e:
            raise HTTPException(status_code=401, detail=e.__str__())
            
        user = db.query(User).filter(User.tenant_id == x_tenant_id, User.username == username).first()
        if not user:
            raise HTTPException(status_code=401, detail="User tidak terdaftar")
        return user