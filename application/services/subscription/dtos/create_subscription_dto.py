from datetime import date
from enum import Enum
from pydantic import BaseModel
from typing import Optional

class BillingCycle(str, Enum):
    MONTHLY = "monthly"
    YEARLY = "yearly"
    WEEKLY = "weekly"
    QUARTERLY = "quarterly"

class CreateSubscriptionDto(BaseModel):
    name: str
    amount: float
    currency: str = "USD"
    billing_cycle: BillingCycle
    start_date: Optional[date] = None
    renewal_date: date
    category: Optional[str] = None
    notes: Optional[str] = None
