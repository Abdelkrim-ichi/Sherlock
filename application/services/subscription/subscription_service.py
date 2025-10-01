from datetime import date
from typing import List, Optional
from uuid import UUID
from domain.ports.subscription_repository_port import SubscriptionRepositoryPort
from domain.models.subscription import Subscription, BillingCycle
from application.dtos.subscription_dto import SubscriptionCreateDto, SubscriptionUpdateDto

class SubscriptionService:
    def __init__(self, repository: SubscriptionRepositoryPort):
        self._repository = repository

    async def create_subscription(self, user_id: str, subscription_dto: SubscriptionCreateDto) -> Subscription:
        # Prepare subscription data for repository
        subscription_data = {
            "user_id": user_id,
            "name": subscription_dto.name,
            "amount": subscription_dto.amount,
            "currency": subscription_dto.currency,
            "billing_cycle": subscription_dto.billing_cycle,
            "start_date": subscription_dto.start_date,
            "renewal_date": subscription_dto.renewal_date,
            "category": subscription_dto.category,
            "notes": subscription_dto.notes,
            "is_active": True
        }
        
        # Delegate to repository for domain object creation
        return await self._repository.create_subscription(subscription_data)

    async def update_subscription(
        self, 
        subscription_id: UUID, 
        user_id: str, 
        subscription_dto: SubscriptionUpdateDto
    ) -> Optional[Subscription]:
        subscription = await self._repository.find_by_id(subscription_id)
        if not subscription or str(subscription.user_id) != user_id:
            return None

        # Update subscription fields from DTO
        if subscription_dto.name is not None:
            subscription.name = subscription_dto.name
        if subscription_dto.amount is not None:
            subscription.amount = subscription_dto.amount
        if subscription_dto.currency is not None:
            subscription.currency = subscription_dto.currency
        if subscription_dto.billing_cycle is not None:
            subscription.billing_cycle = BillingCycle(subscription_dto.billing_cycle)
        if subscription_dto.start_date is not None:
            subscription.start_date = subscription_dto.start_date
        if subscription_dto.renewal_date is not None:
            subscription.renewal_date = subscription_dto.renewal_date
        if subscription_dto.category is not None:
            subscription.category = subscription_dto.category
        if subscription_dto.notes is not None:
            subscription.notes = subscription_dto.notes
        if subscription_dto.is_active is not None:
            subscription.is_active = subscription_dto.is_active

        return await self._repository.update(subscription)

    async def delete_subscription(self, subscription_id: UUID, user_id: str) -> bool:
        subscription = await self._repository.find_by_id(subscription_id)
        if not subscription or str(subscription.user_id) != user_id:
            return False
        return await self._repository.delete(subscription_id)

    async def get_user_subscriptions(self, user_id: str) -> List[Subscription]:
        # Handle user_id - convert to UUID if it's a string
        uid = UUID(user_id) if isinstance(user_id, str) else user_id
        return await self._repository.find_by_user_id(uid)

    async def get_upcoming_renewals(self, user_id: str, days: int = 7) -> List[Subscription]:
        # Handle user_id - convert to UUID if it's a string
        uid = UUID(user_id) if isinstance(user_id, str) else user_id
        return await self._repository.find_upcoming_renewals(uid, days)
