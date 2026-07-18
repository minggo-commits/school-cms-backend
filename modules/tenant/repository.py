from sqlalchemy.orm import Session
from .models import Tenant

class TenantRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, tenant_id: str):
        return self.db.query(Tenant).filter(Tenant.id == tenant_id).first()

    def create(self, tenant_id: str, name: str, plan: str):
        db_tenant = Tenant(id=tenant_id, name=name, plan=plan)
        self.db.add(db_tenant)
        self.db.commit()
        self.db.refresh(db_tenant)
        return db_tenant