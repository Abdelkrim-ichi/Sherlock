from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

class NotificationType(str, Enum):
    EMAIL = "email"
    SMS = "sms"
    PUSH = "push"

class NotificationStatus(str, Enum):
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"

class Notification:
    def __init__(
        self,
        id: UUID,
        user_id: UUID,
        type: NotificationType,
        content: str,
        status: NotificationStatus = NotificationStatus.PENDING,
        created_at: datetime = datetime.utcnow(),
        sent_at: Optional[datetime] = None
    ):
        self.id = id
        self.user_id = user_id
        self.type = type
        self.content = content
        self.status = status
        self.created_at = created_at
        self.sent_at = sent_at
