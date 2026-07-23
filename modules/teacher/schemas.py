from pydantic import BaseModel

class TeacherCreate(BaseModel):
    nip: str
    name: str
    subject: str 

class TeacherResponse(BaseModel):
    id: int
    tenant_id: str
    nip: str
    name: str
    subject: str

    class Config:
        from_attributes = True

