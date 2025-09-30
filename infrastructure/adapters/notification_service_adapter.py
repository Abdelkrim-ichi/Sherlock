"""Notification Service Adapter - Infrastructure implementation of NotificationServicePort"""
from typing import List
from uuid import UUID
from domain.ports.notification_service_port import NotificationServicePort
from domain.models.notification import Notification, NotificationType, NotificationStatus
from infrastructure.clients.email_client import EmailClient
from infrastructure.clients.sms_client import SMSClient
from infrastructure.repositories.sqlalchemy.notification_repository import SQLAlchemyNotificationRepository

class NotificationServiceAdapter(NotificationServicePort):
    """Infrastructure implementation of NotificationServicePort"""
    
    def __init__(
        self, 
        email_client: EmailClient, 
        sms_client: SMSClient,
        notification_repository: SQLAlchemyNotificationRepository
    ):
        self._email_client = email_client
        self._sms_client = sms_client
        self._notification_repository = notification_repository
    
    async def send_notification(self, user_id: UUID, message: str, notification_type: str) -> bool:
        """Send notification via appropriate channel"""
        try:
            if notification_type == "email":
                success = await self._email_client.send_email(user_id, message)
            elif notification_type == "sms":
                success = await self._sms_client.send_sms(user_id, message)
            elif notification_type == "push":
                success = await self._send_push_notification(user_id, message)
            else:
                return False
            
            # Save notification to database
            if success:
                await self._save_notification(user_id, message, notification_type)
            
            return success
        except Exception:
            return False
    
    async def get_user_notifications(self, user_id: UUID) -> List[Notification]:
        """Get all notifications for a user"""
        return await self._notification_repository.find_by_user_id(user_id)
    
    async def mark_notification_as_read(self, notification_id: UUID, user_id: UUID) -> bool:
        """Mark notification as read"""
        notification = await self._notification_repository.find_by_id(notification_id)
        if not notification or str(notification.user_id) != str(user_id):
            return False
        
        notification.status = NotificationStatus.READ
        await self._notification_repository.update(notification)
        return True
    
    async def _send_push_notification(self, user_id: UUID, message: str) -> bool:
        """Send push notification (placeholder implementation)"""
        # TODO: Implement actual push notification service
        return True
    
    async def _save_notification(self, user_id: UUID, message: str, notification_type: str) -> None:
        """Save notification to database"""
        from datetime import datetime
        
        notification = Notification(
            id=UUID(),
            user_id=user_id,
            message=message,
            notification_type=NotificationType(notification_type),
            status=NotificationStatus.SENT,
            sent_at=datetime.utcnow()
        )
        
        await self._notification_repository.save(notification)
