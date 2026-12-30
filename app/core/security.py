import jwt

from pwdlib import PasswordHash
from datetime import datetime , timezone, timedelta

from app.core.config import settings

password_hasher = PasswordHash.recommended()


def hash_password(password:str)->str:
    return password_hasher.hash(password)


def verify_password(password:str, password_hash:str)->bool:
    return password_hasher.verify(password,password_hash)
    
    
def create_token(emp_id:str, role:str)->str:
    payload = {
        "sub": emp_id,
        "role":role,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=60)
    }
    
    return jwt.encode(payload, settings.jwt_secret, algorithm="HS256")

