from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID
from domain.models.user import User

class IAuthService(ABC):
    @abstractmethod
    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        pass

    @abstractmethod
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        pass

    @abstractmethod
    def get_password_hash(self, password: str) -> str:
        pass

    @abstractmethod
    def create_access_token(self, user_id: UUID) -> str:
        pass
