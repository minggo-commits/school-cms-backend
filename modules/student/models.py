from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from core.database import Base

class StudentProfile(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String(50), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    nisn = Column(String(10), nullable=False)
    name = Column(String(100), nullable=False)
    classroom = Column(String(20), nullable=False)

    __table_args__ = (
        UniqueConstraint('tenant_id', 'nisn', name='_tenant_nisn_uc'),
    )