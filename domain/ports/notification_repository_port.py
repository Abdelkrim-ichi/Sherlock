"""Notification Repository Port - Domain interface for notification persistence"""
from abc import ABC, abstractmethod
from typing import Optional, List
from uuid import UUID
from domain.models.notification import Notification

class NotificationRepositoryPort(ABC):
    """Abstract repository for notification persistence"""
    
    @abstractmethod
    async def find_by_id(self, notification_id: UUID) -> Optional[Notification]:
        pass
    
    @abstractmethod
    async def find_by_user_id(self, user_id: UUID) -> List[Notification]:
        pass
    
    @abstractmethod
    async def save(self, notification: Notification) -> Notification:
        pass
    
    @abstractmethod
    async def update(self, notification: Notification) -> Notification:
        pass
    
    @abstractmethod
    async def delete(self, notification_id: UUID) -> bool:
        pass
