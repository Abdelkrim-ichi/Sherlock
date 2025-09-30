from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID
from domain.models.user import User

class IUserService(ABC):
    @abstractmethod
    async def get_user_by_id(self, user_id: UUID) -> Optional[User]:
        pass

    @abstractmethod
    async def get_user_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    async def create_user(self, email: str, password: str, **kwargs) -> User:
        pass

    @abstractmethod
    async def update_user(self, user_id: UUID, **kwargs) -> Optional[User]:
        pass

    @abstractmethod
    async def delete_user(self, user_id: UUID) -> bool:
        pass
