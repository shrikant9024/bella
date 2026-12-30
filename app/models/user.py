
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime, timezone
from uuid import uuid4
from enum import StrEnum
class Role(StrEnum):
    EMPLOYEE = "employee"
    MANAGER = "manager"
    
    
class User(BaseModel):
    emp_id : str = Field(default_factory=lambda:str(uuid4()))
    name: str
    email:EmailStr
    password_hash : str
    role: Role = Role.EMPLOYEE
    created_at :datetime = Field(default_factory = lambda:datetime.now(timezone.utc))
    
class RegisterRequest(BaseModel):
    email: EmailStr
    name : str
    password: str = Field(min_length=8)
    
class LoginRequest(BaseModel):
    email:str
    password: str
    
    
    