from uuid import UUID
from app.application.services.notification.notification_service import NotificationService

async def handle_user_registered_event(user_id: UUID, notification_service: NotificationService):
    message = "Welcome to Subscription Sherlock! Get started by adding your first subscription."
    await notification_service.send_notification(
        user_id,
        message,
        "email"
    )

async def handle_password_changed_event(user_id: UUID, notification_service: NotificationService):
    message = "Your password has been successfully changed."
    await notification_service.send_notification(
        user_id,
        message,
        "email"
    )
