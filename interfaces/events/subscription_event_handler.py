from uuid import UUID
from app.domain.models.subscription import Subscription
from app.application.services.notification.notification_service import NotificationService

async def handle_subscription_created_event(subscription: Subscription, notification_service: NotificationService):
    message = f"New subscription created: {subscription.name}"
    await notification_service.send_notification(
        subscription.user_id,
        message,
        "email"
    )

async def handle_subscription_renewal_event(subscription: Subscription, days: int, notification_service: NotificationService):
    message = f"Your subscription {subscription.name} will renew in {days} days"
    await notification_service.send_notification(
        subscription.user_id,
        message,
        "email"
    )
