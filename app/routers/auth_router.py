
from fastapi import APIRouter
from fastapi import Depends

from app.models.user import LoginRequest,RegisterRequest
from app.controllers.user_controller import UserController
from app.core.auth import CurrentUser, get_current_user


router = APIRouter(prefix="/auth",tags=["user"])


@router.post("/login")
def login(body:LoginRequest):
    return UserController.login(body)



@router.post("/signup")
def signup(body:RegisterRequest):
    return UserController.register_user(body)



@router.get("/me")
def get_me(user:CurrentUser = Depends(get_current_user)):
    return user