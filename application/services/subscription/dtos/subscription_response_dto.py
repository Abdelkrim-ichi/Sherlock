from datetime import date
from enum import Enum
from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class BillingCycle(str, Enum):
    MONTHLY = "monthly"
    YEARLY = "yearly"
    WEEKLY = "weekly"
    QUARTERLY = "quarterly"

class SubscriptionResponseDto(BaseModel):
    id: UUID
    user_id: UUID
    name: str
    amount: float
    currency: str
    billing_cycle: BillingCycle
    start_date: date
    renewal_date: date
    category: Optional[str] = None
    notes: Optional[str] = None
    is_active: bool

    @classmethod
    def from_domain(cls, subscription):
        return cls(
            id=subscription.id,
            user_id=subscription.user_id,
            name=subscription.name,
            amount=subscription.amount,
            currency=subscription.currency,
            billing_cycle=subscription.billing_cycle,
            start_date=subscription.start_date,
            renewal_date=subscription.renewal_date,
            category=subscription.category,
            notes=subscription.notes,
            is_active=subscription.is_active
        )
