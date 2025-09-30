from sqlalchemy import Column, String, Float, DateTime, ForeignKey, Enum, CHAR
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from infrastructure.database.connection import Base
from domain.models.payment import PaymentStatus, PaymentMethod

class PaymentModel(Base):
    __tablename__ = "payments"
    
    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    subscription_id = Column(CHAR(36), ForeignKey("subscriptions.id", ondelete="CASCADE"), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    currency = Column(String(3), nullable=False)
    status = Column(Enum(PaymentStatus), nullable=False, index=True)
    method = Column(Enum(PaymentMethod), nullable=False)
    transaction_id = Column(String(255), nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    processed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("UserModel", back_populates="payments")
    subscription = relationship("SubscriptionModel", back_populates="payments")
    
    def to_domain(self):
        from domain.models.payment import Payment
        return Payment(
            id=self.id,
            user_id=self.user_id,
            subscription_id=self.subscription_id,
            amount=self.amount,
            currency=self.currency,
            status=self.status,
            method=self.method,
            transaction_id=self.transaction_id,
            created_at=self.created_at,
            processed_at=self.processed_at
        )
    
    @classmethod
    def from_domain(cls, payment):
        return cls(
            id=payment.id,
            user_id=payment.user_id,
            subscription_id=payment.subscription_id,
            amount=payment.amount,
            currency=payment.currency,
            status=payment.status,
            method=payment.method,
            transaction_id=payment.transaction_id,
            created_at=payment.created_at,
            processed_at=payment.processed_at
        )
