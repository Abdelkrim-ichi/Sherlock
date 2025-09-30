from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

class UserRole(str, Enum):
    BASIC = "basic"
    PREMIUM = "premium"
    ADMIN = "admin"

class User:
    def __init__(
        self,
        id: UUID,
        email: str,
        hashed_password: str,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        role: UserRole = UserRole.BASIC,
        is_active: bool = True,
        created_at: datetime = datetime.utcnow(),
        updated_at: datetime = datetime.utcnow()
    ):
        self.id = id
        self.email = email
        self.hashed_password = hashed_password
        self.first_name = first_name
        self.last_name = last_name
        self.role = role
        self.is_active = is_active
        self.created_at = created_at
        self.updated_at = updated_at

    def get_full_name(self) -> str:
        return f"{self.first_name or ''} {self.last_name or ''}".strip()
