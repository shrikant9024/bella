from datetime import date, datetime

from fastapi import HTTPException
from zoneinfo import ZoneInfo


from app.database.punch import PunchRepository
from app.core.auth import Depends
from app.models.punch import PunchEvent, PunchRequest, PunchType
from app.core.exceptions import Conflict
from app.clients.redis_client import r

IST = ZoneInfo("Asia/Kolkata")

class PunchController:
    repo = PunchRepository()

    @classmethod
    def get_punches(cls, emp_id: str) -> list[PunchEvent]:
        punches = cls.repo.get_punches(emp_id)
        if not punches:
            raise HTTPException(404, "Punch with employee Id not found")
        return punches

    @classmethod
    def create_punch(cls,emp_id:str, request: PunchRequest) -> dict:
        


        event = PunchEvent(emp_id=emp_id,**request.model_dump())
        today = datetime.now(IST).date()
        punches = cls.get_day_punch(event.emp_id,today)
        last_punch  = punches[-1] if punches else None
        
        # rule 1 -> first punch cannot be out
        if last_punch is None and event.punch_type == PunchType.OUT:
            raise Conflict("Punch in first")
        
        
        
        # rule 2 -> same type cant we twice 
        if last_punch is not None and last_punch.punch_type == event.punch_type:
            raise Conflict("Duplicate Punch not allowed")
        
        key = f"punch:{request.emp_id}:{request.punch_type}"
        if not r.set(key,1,nx=True,ex=60):
            raise Conflict("Please wait before punching again")

        saved = cls.repo.create_punch(event)
        
        if not saved:
            raise Conflict("Duplicate Punch")
        return {"message": "Punch saved successfully"}

    @classmethod
    def get_day_punch(cls, emp_id: str, day: date) -> list[PunchEvent]:
        punches = cls.repo.get_day_punch(emp_id, day)
        return punches
