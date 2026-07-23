from pydantic import BaseModel

class StudentCreate(BaseModel):
    nisn: str
    name: str
    classroom: str

class StudentResponse(BaseModel):
    id: int
    tenant_id: str
    nisn: str
    name: str
    classroom: str
    class Config:
        from_attributes = True