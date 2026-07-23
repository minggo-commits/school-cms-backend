from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from core.database import Base

class TeacherProfile(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(String(50), ForeignKey("tenants.id", ondelete="CASCADE"), nullable=False, index=True)
    teacher_id = Column(String(10), nullable=False)
    name = Column(String(100), nullable=False)
    subject = Column(String(50), nullable=False)

    __table_args__ = (
        UniqueConstraint('tenant_id', 'teacher_id', name='_tenant_teacher_id_uc'),
    )