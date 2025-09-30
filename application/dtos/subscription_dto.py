"""Subscription Data Transfer Objects."""
from dataclasses import dataclass
from typing import Optional
from datetime import date

@dataclass
class SubscriptionCreateDto:
    name: str
    amount: float
    currency: str
    billing_cycle: str
    start_date: date
    renewal_date: date
    category: Optional[str] = None
    notes: Optional[str] = None

@dataclass
class SubscriptionUpdateDto:
    name: Optional[str] = None
    amount: Optional[float] = None
    currency: Optional[str] = None
    billing_cycle: Optional[str] = None
    start_date: Optional[date] = None
    renewal_date: Optional[date] = None
    category: Optional[str] = None
    notes: Optional[str] = None
    is_active: Optional[bool] = None
