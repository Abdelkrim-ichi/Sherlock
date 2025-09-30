from abc import ABC, abstractmethod
from typing import List
from uuid import UUID
from domain.models.notification import Notification

class NotificationServicePort(ABC):
    @abstractmethod
    async def send_notification(self, user_id: UUID, message: str, notification_type: str) -> bool:
        pass

    @abstractmethod
    async def get_user_notifications(self, user_id: UUID) -> List[Notification]:
        pass

    @abstractmethod
    async def mark_notification_as_read(self, notification_id: UUID, user_id: UUID) -> bool:
        pass
