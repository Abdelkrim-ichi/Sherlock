from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID
from jose import jwt
from passlib.context import CryptContext
from domain.ports.user_repository_port import UserRepositoryPort
from domain.models.user import User
from application.services.user.interfaces.iauth_service import IAuthService
from config.settings import settings

class AuthService(IAuthService):
    def __init__(self, user_repository: UserRepositoryPort):
        self._user_repository = user_repository
        self._pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        user = await self._user_repository.find_by_email(email)
        if not user or not self.verify_password(password, user.hashed_password):
            return None
        if not user.is_active:
            return None
        return user

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return self._pwd_context.verify(plain_password, hashed_password)

    def get_password_hash(self, password: str) -> str:
        # Truncate password to 72 bytes for bcrypt compatibility
        if len(password.encode('utf-8')) > 72:
            password = password[:72]
        return self._pwd_context.hash(password)

    def create_access_token(self, user_id: UUID) -> str:
        expires = datetime.utcnow() + timedelta(hours=1)
        to_encode = {"sub": str(user_id), "exp": expires}
        return jwt.encode(to_encode, settings.jwt_secret, algorithm="HS256")
    
    async def get_current_user(self, user_id: UUID) -> Optional[User]:
        """Get current user by ID"""
        return await self._user_repository.find_by_id(user_id)
    
    async def get_current_user_from_token(self, token: str) -> dict:
        """Get current user from JWT token - returns user data for CurrentUser"""
        from fastapi import HTTPException
        from jose import JWTError, jwt
        from config.settings import settings
        
        credentials_exception = HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
        try:
            payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
            user_id: str = payload.get("sub")
            if user_id is None:
                raise credentials_exception
        except JWTError:
            raise credentials_exception
        
        # Get user from repository
        user = await self._user_repository.find_by_id(UUID(user_id))
        if user is None:
            raise credentials_exception
        
        if not user.is_active:
            raise HTTPException(
                status_code=400,
                detail="Inactive user"
            )
        
        return {
            "id": user.id,
            "email": user.email,
            "role": user.role
        }
