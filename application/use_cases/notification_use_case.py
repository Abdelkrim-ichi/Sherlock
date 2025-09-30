# app/application/use_cases/notification_use_case.py

from uuid import UUID
from typing import List
from app.domain.models.notification import Notification
from app.application.services.notification_service import NotificationService


class NotificationUseCase:
    """
    Cas d’usage : déclenchement de notification.
    """

    def __init__(self, notification_service: NotificationService):
        self.notification_service = notification_service

    async def send(self, notification: Notification) -> bool:
        return await self.notification_service.send_notification(notification)
