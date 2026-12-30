from enum import StrEnum
from pydantic import BaseModel, Field, model_validator
from uuid import uuid4
from datetime import date, datetime, timezone
import time
from typing import Literal


class LeaveStatus(StrEnum):
    PENDING = "pending"
    APPROVED = "approved"
    CANCELLED = "cancelled"
    REJECTED  = "rejected"

class LeaveStatusUpdate(BaseModel):
    status: Literal[LeaveStatus.REJECTED, LeaveStatus.APPROVED, LeaveStatus.CANCELLED]
    
    
class LeaveRequest(BaseModel):
    emp_id:str 
    from_date: date
    to_date: date
    reason: str
    
    
@model_validator(mode="after")
def check_status(self):
    if self.to_date < self.from_date:
        raise ValueError (" from date cant be greater than to date")
    return self 
    
    
class Leave(LeaveRequest):
    leave_id: str = Field(default_factory=lambda:str(uuid4()))
    status:LeaveStatus =  LeaveStatus.PENDING
    created_at: datetime = Field(default_factory = lambda:datetime.now(timezone.utc))