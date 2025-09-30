from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

class PaymentStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"

class PaymentMethod(str, Enum):
    CREDIT_CARD = "credit_card"
    PAYPAL = "paypal"
    BANK_TRANSFER = "bank_transfer"

class Payment:
    def __init__(
        self,
        id: UUID,
        user_id: UUID,
        subscription_id: UUID,
        amount: float,
        currency: str,
        status: PaymentStatus,
        method: PaymentMethod,
        transaction_id: Optional[str] = None,
        created_at: datetime = datetime.utcnow(),
        processed_at: Optional[datetime] = None
    ):
        self.id = id
        self.user_id = user_id
        self.subscription_id = subscription_id
        self.amount = amount
        self.currency = currency
        self.status = status
        self.method = method
        self.transaction_id = transaction_id
        self.created_at = created_at
        self.processed_at = processed_at
