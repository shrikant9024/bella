
from app.database.leave import LeaveRepository
from app.models.leave import Leave, LeaveRequest, LeaveStatus
from app.core.exceptions import Conflict, NotFound

class LeaveController:
    leave_repo = LeaveRepository()
    
    
    @classmethod
    def create_leaves(cls,leave:LeaveRequest )->Leave:
        leave_obj = Leave(**leave.model_dump())
        
        if cls.leave_repo.has_overlap(leave.emp_id,leave.from_date, leave.to_date):
            raise Conflict("Invalid Leave/ Already applied")
        
        cls.leave_repo.create_leaves(leave_obj)
        
        return leave_obj
    
    
    @classmethod
    def get_leaves(cls, emp_id:str)->list[Leave]:
        return cls.leave_repo.get_leaves(emp_id)
    
    
    @classmethod
    def update_leave_status(cls, leave_id:str, status:LeaveStatus)->Leave:
        leave = cls.leave_repo.get_leave(leave_id)
        if leave is None:
            raise NotFound("Leave Not found with leave id")
        
        updated = cls.leave_repo.update_leave_status(leave_id,status)
        if not updated:
            raise Conflict("Leave cannot be updated")
        
        return cls.leave_repo.get_leave(leave_id)
        
        
    
    
    
    
    
        
        
    