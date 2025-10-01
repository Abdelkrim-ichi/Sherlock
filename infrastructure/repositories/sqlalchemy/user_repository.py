from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from uuid import UUID, uuid4
from datetime import datetime

from domain.models.user import User, UserRole
from domain.ports.user_repository_port import UserRepositoryPort
from infrastructure.database.models.user_model import UserModel

class SQLAlchemyUserRepository(UserRepositoryPort):
    """SQLAlchemy implementation of UserRepositoryPort"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def find_by_id(self, user_id: UUID) -> Optional[User]:
        """Find user by ID"""
        # Convert UUID to string for comparison with database
        user_id_str = str(user_id)
        
        user_model = self.db.query(UserModel).filter(UserModel.id == user_id_str).first()
        
        if user_model:
            return user_model.to_domain()
        return None
    
    async def find_by_email(self, email: str) -> Optional[User]:
        """Find user by email"""
        user_model = self.db.query(UserModel).filter(UserModel.email == email).first()
        if user_model:
            return user_model.to_domain()
        return None
    
    async def create_user(self, user_data: Dict[str, Any]) -> User:
        """Create new user from data dictionary"""
        # Create domain object
        user = User(
            id=uuid4(),
            email=user_data["email"],
            hashed_password=user_data["hashed_password"],
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            role=user_data["role"],
            is_active=user_data["is_active"]
        )
        
        # Convert to model and save
        user_model = UserModel.from_domain(user)
        self.db.add(user_model)
        self.db.commit()
        self.db.refresh(user_model)
        return user_model.to_domain()
    
    async def save(self, user: User) -> User:
        """Save user to database"""
        user_model = UserModel.from_domain(user)
        self.db.add(user_model)
        self.db.commit()
        self.db.refresh(user_model)
        return user_model.to_domain()
    
    async def update(self, user: User) -> User:
        """Update user in database"""
        user_model = self.db.query(UserModel).filter(UserModel.id == str(user.id)).first()
        if user_model:
            user_model.email = user.email
            user_model.hashed_password = user.hashed_password
            user_model.first_name = user.first_name
            user_model.last_name = user.last_name
            user_model.role = user.role
            user_model.is_active = user.is_active
            user_model.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(user_model)
            return user_model.to_domain()
        return user
    
    async def delete(self, user_id: UUID) -> bool:
        """Delete user from database"""
        user_model = self.db.query(UserModel).filter(UserModel.id == str(user_id)).first()
        if user_model:
            self.db.delete(user_model)
            self.db.commit()
            return True
        return False
    
    async def find_all(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Find all users with pagination"""
        user_models = self.db.query(UserModel).offset(skip).limit(limit).all()
        return [user_model.to_domain() for user_model in user_models]
    
    async def find_active_users(self) -> List[User]:
        """Find all active users"""
        user_models = self.db.query(UserModel).filter(UserModel.is_active == True).all()
        return [user_model.to_domain() for user_model in user_models]