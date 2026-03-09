from fastapi import APIRouter
from app.controllers.auth_controller import register_user, login_user
from app.schemas.user_schema import UserRegister, UserLogin

router = APIRouter()

@router.post("/register")
def register(data:UserRegister):
    return register_user(data)


@router.post("/login")
def login(data:UserLogin):
    return login_user(data)