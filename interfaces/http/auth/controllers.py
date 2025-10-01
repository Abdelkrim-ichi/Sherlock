from fastapi import HTTPException, status, Response
from application.services.user.auth_service import AuthService
from application.services.user.user_service import UserService
from application.dtos.user_dto import UserCreateDto
from interfaces.http.auth.schemas import Token

async def login(email: str, password: str, auth_service: AuthService, response: Response) -> dict:
    user = await auth_service.authenticate_user(email, password)
    if not user:
        raise HTTPException(...)
    access_token = auth_service.create_access_token(user.id)
        
        # Set HTTPOnly cookie
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,      # ← Prevents JavaScript access
        secure=False,        # ← Only sent over HTTPS
        samesite="lax",     # ← CSRF protection
        max_age=3600        # ← 1 hour expiration
    )
    
    return {"message": "Login successful"}

async def register(email: str, password: str, user_service: UserService) -> dict:
    # Create UserCreateDto
    user_dto = UserCreateDto(
        email=email,
        password=password,
        first_name="",  # Default values for registration
        last_name=""
    )
    user = await user_service.create_user(user_dto)
    return {"message": "User created successfully", "user_id": str(user.id)}
