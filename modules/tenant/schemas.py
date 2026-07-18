from pydantic import BaseModel

class TenantCreate(BaseModel):
    id: str
    name: str
    plan: str = "free"

class TenantResponse(BaseModel):
    id: str
    name: str
    plan: str
    is_active: bool
    class Config:
        from_attributes = True