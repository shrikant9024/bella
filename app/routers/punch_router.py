
from fastapi import APIRouter
from datetime import date
from fastapi import Depends

from app.models.punch import PunchRequest
from app.core.auth import CurrentUser, get_current_user
from app.controllers.punch_controller import PunchController


router = APIRouter(prefix="/punch", tags=["punches"])



@router.post("", status_code=201)
def create_punch(body: PunchRequest,user:CurrentUser = Depends(get_current_user)):
    return PunchController.create_punch(body)   

@router.get("",status_code=200)
def get_all_punches(emp_id:str):
    return PunchController.get_punches(emp_id)

@router.get("/{emp_id}", status_code=200)
def get_day_punch(emp_id:str, date:date):
    return PunchController.get_day_punch(emp_id,date)