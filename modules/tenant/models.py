from sqlalchemy import Column, String, DateTime, Boolean
from datetime import datetime
from core.database import Base

class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(String(50), primary_key=True, index=True) 
    name = Column(String(100), nullable=False)
    plan = Column(String(20), default="free")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)