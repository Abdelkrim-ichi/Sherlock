from datetime import date, datetime
from enum import Enum
from typing import Optional
from uuid import UUID

class BillingCycle(str, Enum):
    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    YEARLY = "yearly"

class Subscription:
    def __init__(
        self,
        id: UUID,
        user_id: UUID,
        name: str,
        amount: float,
        currency: str = "EUR",
        billing_cycle: BillingCycle = BillingCycle.MONTHLY,
        start_date: date = None,
        renewal_date: date = None,
        category: Optional[str] = None,
        notes: Optional[str] = None,
        is_active: bool = True,
        created_at: datetime = None,
        updated_at: datetime = None
    ):
        self.id = id
        self.user_id = user_id
        self.name = name
        self.amount = amount
        self.currency = currency
        self.billing_cycle = billing_cycle
        self.start_date = start_date or date.today()
        self.renewal_date = renewal_date or self._calculate_renewal_date()
        self.category = category
        self.notes = notes
        self.is_active = is_active
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def _calculate_renewal_date(self) -> date:
        """Calculate next renewal date based on billing cycle"""
        from dateutil.relativedelta import relativedelta
        
        if self.billing_cycle == BillingCycle.MONTHLY:
            return self.start_date + relativedelta(months=1)
        elif self.billing_cycle == BillingCycle.QUARTERLY:
            return self.start_date + relativedelta(months=3)
        elif self.billing_cycle == BillingCycle.YEARLY:
            return self.start_date + relativedelta(years=1)
        return self.start_date
