
from app.database.user import UserRepository
from app.models.user import RegisterRequest, LoginRequest,User
from app.core.security import hash_password,verify_password,create_token
from app.core.exceptions import Conflict, Unauthorized

class UserController:
    user_repo = UserRepository()
    
    
    @classmethod
    def register_user(cls,request:RegisterRequest):
        user = User(
            name=request.name,
            email=request.email,
            password_hash=hash_password(request.password)
        )
        
        if not cls.user_repo.create_user(user):
            raise Conflict("user with email already exists")
        
        return {"message":"Registered User Successfully", "emp_id":user.emp_id}
    
    @classmethod
    def login(cls, request:LoginRequest)->dict:
        user = cls.user_repo.get_user(request.email)
        
        if user is None or not verify_password(request.password,user.password_hash):
            raise Unauthorized("Invalid email or password")
        
        token = create_token(user.emp_id,user.role)
        return {"access_token":token,"token_type":"Bearer"}
    

        
        