from .models import Student

class StudentRepository:

    def __init__(self, db):
        self.db = db

    def find_by_nisn(self, nisn):

        return (
            self.db.query(Student)
            .filter(Student.nisn == nisn)
            .first()
        )

    def create(self, request):

        student = Student(
            nisn=request.nisn,
            username=request.username,
            password=request.password
        )

        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)

        return student