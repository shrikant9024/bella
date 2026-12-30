import jwt

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from pydantic import BaseModel
from app.models.user import Role
from app.core.config import settings
from app.core.exceptions import Unauthorized



bearer = HTTPBearer(auto_error=False)

class CurrentUser(BaseModel):
    emp_id: str
    role: Role
    
    
def get_current_user(creds:HTTPAuthorizationCredentials = Depends(bearer))->CurrentUser:
    if creds is None:
        raise Unauthorized("Please login to access this resource")
    try:
        payload = jwt.decode(creds.credentials,settings.jwt_secret, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise Unauthorized("Invalid or expired token")
    
    return CurrentUser(
        emp_id=payload["sub"],
        role=payload["role"]
    )