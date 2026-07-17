from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class StudentRegister (BaseModel):
    username: str
    nisn: str
    password: str

