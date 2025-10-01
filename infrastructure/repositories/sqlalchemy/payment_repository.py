"""SQLAlchemy implementation of PaymentRepositoryPort"""
from sqlalchemy.orm import Session
from typing import Optional, List
from uuid import UUID
from datetime import datetime

from domain.models.payment import Payment
from domain.ports.payment_repository_port import PaymentRepositoryPort
from infrastructure.database.models.payment_model import PaymentModel

class SQLAlchemyPaymentRepository(PaymentRepositoryPort):
    """SQLAlchemy implementation of PaymentRepositoryPort"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def find_by_id(self, payment_id: UUID) -> Optional[Payment]:
        """Find payment by ID"""
        payment_model = self.db.query(PaymentModel).filter(
            PaymentModel.id == str(payment_id)
        ).first()
        if payment_model:
            return payment_model.to_domain()
        return None
    
    async def find_by_user_id(self, user_id: UUID) -> List[Payment]:
        """Find all payments for a user"""
        payment_models = self.db.query(PaymentModel).filter(
            PaymentModel.user_id == str(user_id)
        ).order_by(PaymentModel.processed_at.desc()).all()
        return [model.to_domain() for model in payment_models]
    
    async def find_by_subscription_id(self, subscription_id: UUID) -> List[Payment]:
        """Find all payments for a subscription"""
        payment_models = self.db.query(PaymentModel).filter(
            PaymentModel.subscription_id == str(subscription_id)
        ).order_by(PaymentModel.processed_at.desc()).all()
        return [model.to_domain() for model in payment_models]
    
    async def save(self, payment: Payment) -> Payment:
        """Save payment to database"""
        payment_model = PaymentModel.from_domain(payment)
        self.db.add(payment_model)
        self.db.commit()
        self.db.refresh(payment_model)
        return payment_model.to_domain()
    
    async def update(self, payment: Payment) -> Payment:
        """Update payment in database"""
        payment_model = self.db.query(PaymentModel).filter(
            PaymentModel.id == str(payment.id)
        ).first()
        if payment_model:
            payment_model.amount = payment.amount
            payment_model.currency = payment.currency
            payment_model.status = payment.status
            payment_model.payment_method = payment.payment_method
            payment_model.transaction_id = payment.transaction_id
            payment_model.processed_at = payment.processed_at
            
            self.db.commit()
            self.db.refresh(payment_model)
            return payment_model.to_domain()
        return payment
    
    async def delete(self, payment_id: UUID) -> bool:
        """Delete payment from database"""
        payment_model = self.db.query(PaymentModel).filter(
            PaymentModel.id == str(payment_id)
        ).first()
        if payment_model:
            self.db.delete(payment_model)
            self.db.commit()
            return True
        return False

