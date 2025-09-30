from fastapi import HTTPException, status
from application.services.user.auth_service import AuthService
from application.services.user.user_service import UserService
from application.dtos.user_dto import UserCreateDto
from interfaces.http.auth.schemas import Token

async def login(email: str, password: str, auth_service: AuthService) -> Token:
    user = await auth_service.authenticate_user(email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth_service.create_access_token(user.id)
    return Token(access_token=access_token, token_type="bearer")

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
