from fastapi import APIRouter, Depends, status
from interfaces.http.auth.schemas import CurrentUser
from interfaces.http.shared.dependencies import get_current_user
from interfaces.http.user import controllers
from interfaces.http.user.schemas import UserCreateRequest, UserUpdateRequest, UserResponse
from api.dependencies.di import get_user_service
from application.services.user.user_service import UserService

router = APIRouter(prefix="/users", tags=["users"])

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(
    request: UserCreateRequest,
    user_service: UserService = Depends(get_user_service)
):
    return await controllers.create_user(request, user_service)

@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: CurrentUser = Depends(get_current_user),
    user_service: UserService = Depends(get_user_service)
):
    return await controllers.get_user(current_user.id, user_service)

@router.patch("/me", response_model=UserResponse)
async def update_current_user(
    request: UserUpdateRequest,
    current_user: CurrentUser = Depends(get_current_user),
    user_service: UserService = Depends(get_user_service)
):
    return await controllers.update_user(current_user.id, request, user_service)
