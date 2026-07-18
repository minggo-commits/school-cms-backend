from .repository import StudentRepository
from .exceptions import DuplicateStudentException

class StudentService:

    def __init__(self, db):
        self.repository = StudentRepository(db)

    def create_student(self, request):

        # Business Rule

        # cek NISN
        student = self.repository.find_by_nisn(request.nisn)

        if student:
            raise DuplicateStudentException()

        return self.repository.create(request)
    
    def login_student(self, request):
        student = self.repository.find_by_nisn(request.nisn)

        if not student:
            raise Exception("Student not found")

        if student.password != request.password:
            raise Exception("Invalid password")

        return student