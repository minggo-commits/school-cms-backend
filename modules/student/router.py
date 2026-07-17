from fastapi import APIRouter, Depends
from core.database import get_db
from .schemas import StudentRegister
from sqlalchemy.orm import Session
from .service import StudentService

router = APIRouter(
    prefix="/students",
    tags=["students"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=StudentRegister, status_code=201)
async def create_student(request: StudentRegister, db: Session = Depends(get_db)):
    service = StudentService(db)
    return service.create_student(request)

