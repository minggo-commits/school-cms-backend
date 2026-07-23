from .repository import TeacherRepository

class TeacherService:
    
    def __init__(self, db, tenant_id):
        self.repository = TeacherRepository(db, tenant_id)

    def get_all_teachers(self):
        return self.repository.get_all()

    def create_teacher(self, teacher_id: str, name: str, subject: str):
        return self.repository.create(teacher_id, name, subject)