from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Enum, CHAR
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from infrastructure.database.connection import Base
from domain.models.notification import NotificationType, NotificationStatus

class NotificationModel(Base):
    __tablename__ = "notifications"
    
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    type = Column(Enum(NotificationType), nullable=False)
    content = Column(Text, nullable=False)
    status = Column(Enum(NotificationStatus), default=NotificationStatus.PENDING, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    sent_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("UserModel", back_populates="notifications")
    
    def to_domain(self):
        from domain.models.notification import Notification
        return Notification(
            id=self.id,
            user_id=self.user_id,
            type=self.type,
            content=self.content,
            status=self.status,
            created_at=self.created_at,
            sent_at=self.sent_at
        )
    
    @classmethod
    def from_domain(cls, notification):
        return cls(
            id=notification.id,
            user_id=notification.user_id,
            type=notification.type,
            content=notification.content,
            status=notification.status,
            created_at=notification.created_at,
            sent_at=notification.sent_at
        )
