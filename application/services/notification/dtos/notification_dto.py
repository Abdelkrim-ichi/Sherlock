from enum import Enum
from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

class NotificationType(str, Enum):
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"

class NotificationStatus(str, Enum):
    SENT = "sent"
    READ = "read"
    FAILED = "failed"

class NotificationCreateDto(BaseModel):
    user_id: UUID
    notification_type: NotificationType
    recipient: str  # email, phone number, or device token
    subject: Optional[str] = None
    message: str
    metadata: Optional[dict] = None

class NotificationResponseDto(BaseModel):
    id: UUID
    user_id: UUID
    notification_type: NotificationType
    subject: Optional[str]
    message: str
    status: NotificationStatus
    created_at: datetime
    read_at: Optional[datetime]

    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
