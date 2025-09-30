from datetime import date
from enum import Enum
from pydantic import BaseModel
from typing import Optional

class BillingCycle(str, Enum):
    MONTHLY = "monthly"
    YEARLY = "yearly"
    WEEKLY = "weekly"
    QUARTERLY = "quarterly"

class UpdateSubscriptionDto(BaseModel):
    name: Optional[str] = None
    amount: Optional[float] = None
    currency: Optional[str] = None
    billing_cycle: Optional[BillingCycle] = None
    renewal_date: Optional[date] = None
    category: Optional[str] = None
    notes: Optional[str] = None
    is_active: Optional[bool] = None
