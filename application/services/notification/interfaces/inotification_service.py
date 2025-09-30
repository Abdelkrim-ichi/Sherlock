from abc import ABC, abstractmethod
from typing import List
from uuid import UUID
from app.application.services.notification.dtos.notification_dto import (
    NotificationCreateDto, 
    NotificationResponseDto
)

class INotificationService(ABC):
    @abstractmethod
    async def send_notification(self, user_id: UUID, dto: NotificationCreateDto) -> bool:
        pass

    @abstractmethod
    async def get_user_notifications(self, user_id: UUID) -> List[NotificationResponseDto]:
        pass

    @abstractmethod
    async def mark_as_read(self, notification_id: UUID, user_id: UUID) -> bool:
        pass
