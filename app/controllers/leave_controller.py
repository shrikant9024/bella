
from app.database.leave import LeaveRepository
from app.models.leave import Leave, LeaveRequest, LeaveStatus
from app.core.auth import CurrentUser
from app.models.user import Role
from app.core.exceptions import Conflict, NotFound, Forbidden

class LeaveController:
    leave_repo = LeaveRepository()
    
    
    @classmethod
    def create_leaves(cls, emp_id:str,leave:LeaveRequest )->Leave:
        leave_obj = Leave(emp_id=emp_id,**leave.model_dump())
        
        if cls.leave_repo.has_overlap(emp_id,leave.from_date, leave.to_date):
            raise Conflict("Invalid Leave/ Already applied")
        
        cls.leave_repo.create_leaves(leave_obj)
        
        return leave_obj
    
    
    @classmethod
    def get_leaves(cls, emp_id:str)->list[Leave]:
        return cls.leave_repo.get_leaves(emp_id)
    
    
    @classmethod
    def update_leave_status(cls, leave_id:str, status:LeaveStatus,user:CurrentUser)->Leave:
        leave = cls.leave_repo.get_leave(leave_id)
        if leave is None:
            raise NotFound("Leave Not found with leave id")
        
        
        if status == LeaveStatus.CANCELLED:
            if leave.emp_id !=user.emp_id:
                raise Forbidden("You can only cancle your own leave")
            
        else:
            
            if user.role != Role.MANAGER:
                raise Forbidden("Only a manager can do this")
            if leave.emp_id == user.emp_id:
                raise Forbidden("You cannot approve / reject your own leave")
        
        updated = cls.leave_repo.update_leave_status(leave_id,status)
        if not updated:
            raise Conflict("Leave cannot be updated")
        
        return cls.leave_repo.get_leave(leave_id)
        
        
    
    
    
    
    
        
        
    