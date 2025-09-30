# application/use_cases/user_use_case.py

from typing import List, Optional
from uuid import UUID
from domain.models.user import User
from application.services.user.user_service import UserService
from domain.ports.user_repository_port import UserRepositoryPort


class UserUseCase:
    """
    Use case: user operations triggered from API.
    """

    def __init__(self, user_service: UserService):
        self.user_service = user_service

    async def register_user(self, email: str, password: str, first_name: str = None, last_name: str = None) -> User:
        from application.dtos.user_dto import UserCreateDto
        user_dto = UserCreateDto(
            email=email,
            password=password,
            first_name=first_name or "",
            last_name=last_name or ""
        )
        return await self.user_service.create_user(user_dto)

    async def get_user(self, user_id: UUID) -> Optional[User]:
        return await self.user_service.get_user_by_id(user_id)

    async def update_user(self, user_id: UUID, first_name: str = None, last_name: str = None) -> Optional[User]:
        from application.dtos.user_dto import UserUpdateDto
        user_dto = UserUpdateDto(
            first_name=first_name,
            last_name=last_name
        )
        return await self.user_service.update_user(user_id, user_dto)

    async def delete_user(self, user_id: UUID) -> bool:
        return await self.user_service.delete_user(user_id)
    
    async def get_user_profile(self, user_id: UUID) -> Optional[User]:
        return await self.user_service.get_user_by_id(user_id)
