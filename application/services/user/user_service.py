from typing import Optional
from uuid import UUID, uuid4
from domain.ports.user_repository_port import UserRepositoryPort
from domain.models.user import User, UserRole
from application.services.user.auth_service import AuthService
from application.dtos.user_dto import UserCreateDto, UserUpdateDto

class UserService:
    def __init__(self, repository: UserRepositoryPort):
        self._repository = repository
        self._auth_service = AuthService(repository)

    async def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        return await self._repository.find_by_id(user_id)

    async def get_user_by_email(self, email: str) -> Optional[User]:
        return await self._repository.find_by_email(email)

    async def create_user(self, user_dto: UserCreateDto) -> User:
        # Check if user already exists
        existing_user = await self._repository.find_by_email(user_dto.email)
        if existing_user:
            raise ValueError("User with this email already exists")
        
        # Hash password
        hashed_password = self._auth_service.get_password_hash(user_dto.password)
        
        # Create user data for repository
        user_data = {
            "email": user_dto.email,
            "hashed_password": hashed_password,
            "first_name": user_dto.first_name,
            "last_name": user_dto.last_name,
            "role": UserRole.BASIC,
            "is_active": True
        }
        
        # Let repository handle domain object creation
        return await self._repository.create_user(user_data)

    async def update_user(self, user_id: UUID, user_dto: UserUpdateDto) -> Optional[User]:
        user = await self._repository.find_by_id(user_id)
        if not user:
            return None
        
        # Update user fields from DTO
        if user_dto.first_name is not None:
            user.first_name = user_dto.first_name
        if user_dto.last_name is not None:
            user.last_name = user_dto.last_name
        if user_dto.password is not None:
            user.hashed_password = self._auth_service.get_password_hash(user_dto.password)
        
        return await self._repository.update(user)

    async def delete_user(self, user_id: UUID) -> bool:
        return await self._repository.delete(user_id)
