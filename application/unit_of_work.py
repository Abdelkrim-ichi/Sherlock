from abc import ABC, abstractmethod
from app.domain.ports.user_repository_port import UserRepositoryPort
from app.domain.ports.subscription_repository_port import SubscriptionRepositoryPort

class UnitOfWork(ABC):
    @property
    @abstractmethod
    def users(self) -> UserRepositoryPort:
        pass

    @property
    @abstractmethod
    def subscriptions(self) -> SubscriptionRepositoryPort:
        pass

    @abstractmethod
    async def commit(self):
        pass

    @abstractmethod
    async def rollback(self):
        pass
