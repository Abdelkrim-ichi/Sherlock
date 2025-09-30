# app/application/use_cases/subscription_use_case.py

from uuid import UUID
from app.domain.models.subscription import Subscription
from app.application.services.subscription_service import SubscriptionService


class SubscriptionUseCase:
    """
    Cas d’usage : opérations d’abonnement.
    """

    def __init__(self, subscription_service: SubscriptionService):
        self.subscription_service = subscription_service

    async def subscribe_user(self, user_id: UUID, plan_name: str) -> Subscription:
        return await self.subscription_service.subscribe(user_id, plan_name)

    async def cancel_user_subscription(self, subscription_id: UUID) -> None:
        await self.subscription_service.cancel_subscription(subscription_id)
