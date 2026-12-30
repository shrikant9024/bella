from fastapi import APIRouter
from fastapi import Depends
from app.models.leave import LeaveRequest, LeaveStatusUpdate
from app.controllers.leave_controller import LeaveController
from app.core.auth import get_current_user, CurrentUser


router = APIRouter(prefix="/leave",tags=["leaves"])


@router.get("")
def get_leaves(user:CurrentUser=Depends(get_current_user)):
    return LeaveController.get_leaves(user.emp_id)



@router.post("")
def create_leaves(request:LeaveRequest, user:CurrentUser =Depends(get_current_user)):
    return LeaveController.create_leaves(user.emp_id,request)


@router.patch("/{leave_id}/status")
def change_leave_status(status:LeaveStatusUpdate, leave_id:str, user: CurrentUser = Depends(get_current_user)):
    return LeaveController.update_leave_status(leave_id,status.status,user)
    