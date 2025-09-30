"""Notification Data Transfer Objects."""
from dataclasses import dataclass
from typing import Optional
from uuid import UUID

@dataclass
class NotificationCreateDto:
    user_id: UUID
    message: str
    notification_type: str
    recipient: Optional[str] = None
    subject: Optional[str] = None

@dataclass
class NotificationResponseDto:
    id: UUID
    user_id: UUID
    message: str
    notification_type: str
    status: str
    sent_at: Optional[str] = None
