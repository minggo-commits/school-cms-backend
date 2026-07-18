from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String(50), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True)
    username = Column(String(50), nullable=False)
    hashed_password = Column(String(200), nullable=False)
    role = Column(String(20), nullable=False) 

    __table_args__ = (
        UniqueConstraint('tenant_id', 'username', name='_tenant_username_uc'),
    )