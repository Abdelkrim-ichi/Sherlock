from sqlalchemy import Column, String, Float, Date, Boolean, DateTime, Text, ForeignKey, Enum, CHAR
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from infrastructure.database.connection import Base
from domain.models.subscription import BillingCycle

class SubscriptionModel(Base):
    __tablename__ = "subscriptions"
    
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), default="EUR", nullable=False)
    billing_cycle = Column(Enum(BillingCycle), nullable=False)
    start_date = Column(Date, nullable=False)
    renewal_date = Column(Date, nullable=False, index=True)
    category = Column(String(100), nullable=True)
    notes = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    user = relationship("UserModel", back_populates="subscriptions")
    payments = relationship("PaymentModel", back_populates="subscription", cascade="all, delete-orphan")
    
    def to_domain(self):
        from domain.models.subscription import Subscription
        return Subscription(
            id=self.id,
            user_id=self.user_id,
            name=self.name,
            amount=self.amount,
            currency=self.currency,
            billing_cycle=self.billing_cycle,
            start_date=self.start_date,
            renewal_date=self.renewal_date,
            category=self.category,
            notes=self.notes,
            is_active=self.is_active,
            created_at=self.created_at,
            updated_at=self.updated_at
        )
    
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
            is_active=subscription.is_active,
            created_at=subscription.created_at,
            updated_at=subscription.updated_at
        )
