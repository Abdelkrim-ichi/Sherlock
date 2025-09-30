from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID
from domain.models.payment import Payment

class PaymentGatewayPort(ABC):
    @abstractmethod
    async def process_payment(self, user_id: UUID, amount: float, currency: str) -> Optional[Payment]:
        pass

    @abstractmethod
    async def get_payment_status(self, payment_id: UUID) -> Optional[str]:
        pass
