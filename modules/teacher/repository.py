from sqlalchemy.orm import Session
from .models import TeacherProfile

class TeacherRepository:
    def __init__(self, db: Session, tenant_id: str):
        self.db = db
        self.tenant_id = tenant_id 

    def get_all(self):
        return self.db.query(TeacherProfile).filter(TeacherProfile.tenant_id == self.tenant_id).all()

    def create(self, teacher_id: str, name: str, subject: str):
        db_teacher = TeacherProfile(
            tenant_id=self.tenant_id,
            teacher_id=teacher_id,
            name=name,
            subject=subject
        )
        self.db.add(db_teacher)
        self.db.commit()
        self.db.refresh(db_teacher)
        return db_teacher