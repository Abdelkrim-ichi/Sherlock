from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID
from app.application.services.subscription.dtos.create_subscription_dto import CreateSubscriptionDto
from app.application.services.subscription.dtos.update_subscription_dto import UpdateSubscriptionDto
from app.application.services.subscription.dtos.subscription_response_dto import SubscriptionResponseDto

class ISubscriptionService(ABC):
    @abstractmethod
    async def create_subscription(self, user_id: UUID, dto: CreateSubscriptionDto) -> SubscriptionResponseDto:
        pass

    @abstractmethod
    async def update_subscription(
        self, 
        subscription_id: UUID, 
        user_id: UUID, 
        dto: UpdateSubscriptionDto
    ) -> Optional[SubscriptionResponseDto]:
        pass

    @abstractmethod
    async def delete_subscription(self, subscription_id: UUID, user_id: UUID) -> bool:
        pass

    @abstractmethod
    async def get_user_subscriptions(self, user_id: UUID) -> List[SubscriptionResponseDto]:
        pass

    @abstractmethod
    async def get_upcoming_renewals(self, user_id: UUID, days: int = 7) -> List[SubscriptionResponseDto]:
        pass
