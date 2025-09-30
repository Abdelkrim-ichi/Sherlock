from typing import List
from uuid import UUID
from domain.ports.notification_service_port import NotificationServicePort
from domain.models.notification import Notification
from application.dtos.notification_dto import NotificationCreateDto

class NotificationService:
    """Application service for notification orchestration"""
    
    def __init__(self, notification_port: NotificationServicePort):
        self._notification_port = notification_port
    
    async def send_notification(self, user_id: UUID, dto: NotificationCreateDto) -> bool:
        """Send notification through domain port"""
        return await self._notification_port.send_notification(
            user_id, dto.message, dto.notification_type
        )
    
    async def get_user_notifications(self, user_id: UUID) -> List[Notification]:
        """Get user notifications through domain port"""
        return await self._notification_port.get_user_notifications(user_id)
    
    async def mark_notification_as_read(self, notification_id: UUID, user_id: UUID) -> bool:
        """Mark notification as read through domain port"""
        return await self._notification_port.mark_notification_as_read(notification_id, user_id)
