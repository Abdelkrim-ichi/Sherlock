from uuid import UUID
from application.services.user.user_service import UserService
from application.dtos.user_dto import UserCreateDto, UserUpdateDto
from interfaces.http.user.schemas import UserCreateRequest, UserUpdateRequest, UserResponse

async def create_user(request: UserCreateRequest, service: UserService) -> UserResponse:
    # Create UserCreateDto from request
    user_dto = UserCreateDto(
        email=request.email,
        password=request.password,
        first_name=request.first_name,
        last_name=request.last_name
    )
    user = await service.create_user(user_dto)
    return UserResponse.from_domain(user)

async def get_user(user_id: UUID, service: UserService) -> UserResponse:
    user = await service.get_user_by_id(user_id)
    return UserResponse.from_domain(user)

async def update_user(user_id: UUID, request: UserUpdateRequest, service: UserService) -> UserResponse:
    # Create UserUpdateDto from request
    user_dto = UserUpdateDto(
        first_name=request.first_name,
        last_name=request.last_name,
        password=request.password
    )
    user = await service.update_user(user_id, user_dto)
    return UserResponse.from_domain(user)
