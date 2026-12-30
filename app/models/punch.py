
from pydantic import BaseModel, Field
from enum import StrEnum
import time

class PunchType(StrEnum):
    IN  = "in"
    OUT = "out"
    
class PunchEvent(BaseModel):
    emp_id:str
    emp_name:str
    punch_type:PunchType
    punch_time : int = Field(default_factory = lambda:int(time.time()))
    
    

class PunchRequest(BaseModel):
    emp_name: str
    punch_type : PunchType
    
class PunchResponse(BaseModel):
    emp_id: str
    event_id: str
    punch_type: PunchType
    punch_time: int
    message: str
    