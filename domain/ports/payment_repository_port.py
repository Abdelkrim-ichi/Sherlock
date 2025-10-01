"""Payment Repository Port - Interface for payment data persistence"""
from abc import ABC, abstractmethod
from typing import Optional, List
from uuid import UUID
from domain.models.payment import Payment

class PaymentRepositoryPort(ABC):
    """Abstract interface for payment data persistence"""
    
    @abstractmethod
    async def find_by_id(self, payment_id: UUID) -> Optional[Payment]:
        """Find payment by ID"""
        pass
    
    @abstractmethod
    async def find_by_user_id(self, user_id: UUID) -> List[Payment]:
        """Find all payments for a user"""
        pass
    
    @abstractmethod
    async def find_by_subscription_id(self, subscription_id: UUID) -> List[Payment]:
        """Find all payments for a subscription"""
        pass
    
    @abstractmethod
    async def save(self, payment: Payment) -> Payment:
        """Save payment to database"""
        pass
    
    @abstractmethod
    async def update(self, payment: Payment) -> Payment:
        """Update payment in database"""
        pass
    
    @abstractmethod
    async def delete(self, payment_id: UUID) -> bool:
        """Delete payment from database"""
        pass

