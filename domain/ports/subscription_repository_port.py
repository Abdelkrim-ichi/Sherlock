from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from domain.models.subscription import Subscription

class SubscriptionRepositoryPort(ABC):
    @abstractmethod
    async def find_by_id(self, subscription_id: str, user_id: str) -> Optional[Subscription]:
        pass
    
    @abstractmethod
    async def find_by_user_id(self, user_id: str) -> List[Subscription]:
        pass
    
    @abstractmethod
    async def create_subscription(self, subscription_data: Dict[str, Any]) -> Subscription:
        pass
    
    @abstractmethod
    async def save(self, subscription: Subscription) -> Subscription:
        pass
    
    @abstractmethod
    async def update(self, subscription: Subscription) -> Subscription:
        pass
    
    @abstractmethod
    async def delete(self, subscription_id: str, user_id: str) -> bool:
        pass
    
    @abstractmethod
    async def find_upcoming_renewals(self, user_id: str, days: int) -> List[Subscription]:
        pass
