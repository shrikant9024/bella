from fastapi import APIRouter

from app.models.leave import LeaveRequest, LeaveStatusUpdate
from app.controllers.leave_controller import LeaveController


router = APIRouter(prefix="/leave",tags=["leaves"])


@router.get("/{emp_id}")
def get_leaves(emp_id:str):
    return LeaveController.get_leaves(emp_id)



@router.post("")
def create_leaves(request:LeaveRequest):
    return LeaveController.create_leaves(request)


@router.patch("/{leave_id}/status")
def change_leave_status(status:LeaveStatusUpdate, leave_id:str):
    return LeaveController.update_leave_status(leave_id,status.status)
    