from fastapi import APIRouter, Depends, status, Response
from fastapi.security import OAuth2PasswordRequestForm
from interfaces.http.auth import controllers
from interfaces.http.auth.schemas import Token, UserLogin
from api.dependencies.di import get_auth_service, get_user_service
from application.services.user.auth_service import AuthService
from application.services.user.user_service import UserService

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/token")
async def login_for_access_token(
    response: Response, 
    form_data: OAuth2PasswordRequestForm = Depends(),
    auth_service: AuthService = Depends(get_auth_service)
):
    return await controllers.login(form_data.username, form_data.password, auth_service, response)

@router.post("/register", status_code = status.HTTP_201_CREATED)
async def register(
    user: UserLogin,
    user_service: UserService = Depends(get_user_service)
):
    return await controllers.register(user.email, user.password, user_service)
