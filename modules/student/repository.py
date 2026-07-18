from sqlalchemy.orm import Session
from .models import StudentProfile

class StudentRepository:
    def __init__(self, db: Session, tenant_id: str):
        self.db = db
        self.tenant_id = tenant_id # Terkunci otomatis

    def get_all(self):
        return self.db.query(StudentProfile).filter(StudentProfile.tenant_id == self.tenant_id).all()

    def create(self, user_id: int, nisn: str, name: str, classroom: str):
        db_student = StudentProfile(
            tenant_id=self.tenant_id,
            user_id=user_id,
            nisn=nisn,
            name=name,
            classroom=classroom
        )
        self.db.add(db_student)
        self.db.commit()
        self.db.refresh(db_student)
        return db_student