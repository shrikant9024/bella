


class AppError(Exception):
    status_code = 500
    
    def __init__(self, message:str):
        self.message = message
        super().__init__(message)
    
    

class NotFound(AppError):
    status_code = 404
    
    
class Conflict(AppError):
    status_code=409
    
    
    