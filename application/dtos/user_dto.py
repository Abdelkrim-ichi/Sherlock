"""User Data Transfer Objects."""
from dataclasses import dataclass
from typing import Optional

@dataclass
class UserCreateDto:
    email: str
    password: str
    first_name: str
    last_name: str

@dataclass
class UserUpdateDto:
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    password: Optional[str] = None
