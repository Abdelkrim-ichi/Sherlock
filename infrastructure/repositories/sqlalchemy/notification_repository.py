"""SQLAlchemy implementation of NotificationRepositoryPort"""
from sqlalchemy.orm import Session
from typing import Optional, List
from uuid import UUID
from datetime import datetime

from domain.models.notification import Notification
from domain.ports.notification_repository_port import NotificationRepositoryPort
from infrastructure.database.models.notification_model import NotificationModel

class SQLAlchemyNotificationRepository(NotificationRepositoryPort):
    """SQLAlchemy implementation of NotificationRepositoryPort"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def find_by_id(self, notification_id: UUID) -> Optional[Notification]:
        """Find notification by ID"""
        notification_model = self.db.query(NotificationModel).filter(
            NotificationModel.id == str(notification_id)
        ).first()
        if notification_model:
            return notification_model.to_domain()
        return None
    
    async def find_by_user_id(self, user_id: UUID) -> List[Notification]:
        """Find all notifications for a user"""
        notification_models = self.db.query(NotificationModel).filter(
            NotificationModel.user_id == str(user_id)
        ).order_by(NotificationModel.sent_at.desc()).all()
        return [model.to_domain() for model in notification_models]
    
    async def save(self, notification: Notification) -> Notification:
        """Save notification to database"""
        notification_model = NotificationModel.from_domain(notification)
        self.db.add(notification_model)
        self.db.commit()
        self.db.refresh(notification_model)
        return notification_model.to_domain()
    
    async def update(self, notification: Notification) -> Notification:
        """Update notification in database"""
        notification_model = self.db.query(NotificationModel).filter(
            NotificationModel.id == str(notification.id)
        ).first()
        if notification_model:
            notification_model.message = notification.message
            notification_model.notification_type = notification.notification_type
            notification_model.status = notification.status
            notification_model.sent_at = notification.sent_at
            notification_model.read_at = notification.read_at
            notification_model.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(notification_model)
            return notification_model.to_domain()
        return notification
    
    async def delete(self, notification_id: UUID) -> bool:
        """Delete notification from database"""
        notification_model = self.db.query(NotificationModel).filter(
            NotificationModel.id == str(notification_id)
        ).first()
        if notification_model:
            self.db.delete(notification_model)
            self.db.commit()
            return True
        return False
