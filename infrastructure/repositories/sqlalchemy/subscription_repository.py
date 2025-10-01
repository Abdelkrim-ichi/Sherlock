from sqlalchemy.orm import Session
from typing import Optional, List, Dict, Any
from uuid import UUID, uuid4
from datetime import datetime, date

from domain.models.subscription import Subscription, BillingCycle
from domain.ports.subscription_repository_port import SubscriptionRepositoryPort
from infrastructure.database.models.subscription_model import SubscriptionModel

class SQLAlchemySubscriptionRepository(SubscriptionRepositoryPort):
    """SQLAlchemy implementation of SubscriptionRepositoryPort"""
    
    def __init__(self, db: Session):
        self.db = db
    
    async def find_by_id(self, subscription_id: UUID) -> Optional[Subscription]:
        """Find subscription by ID"""
        subscription_model = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.id == str(subscription_id)
        ).first()
        if subscription_model:
            return subscription_model.to_domain()
        return None
    
    async def find_by_user_id(self, user_id: UUID) -> List[Subscription]:
        """Find all subscriptions for a user"""
        subscription_models = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.user_id == str(user_id)
        ).all()
        return [model.to_domain() for model in subscription_models]
    
    async def create_subscription(self, subscription_data: Dict[str, Any]) -> Subscription:
        """Create new subscription from data dictionary"""
        # Handle user_id - convert to UUID if it's a string
        user_id = subscription_data["user_id"]
        if isinstance(user_id, str):
            user_id = UUID(user_id)
        
        # Create domain object
        subscription = Subscription(
            id=uuid4(),
            user_id=user_id,
            name=subscription_data["name"],
            amount=subscription_data["amount"],
            currency=subscription_data["currency"],
            billing_cycle=BillingCycle(subscription_data["billing_cycle"]),
            start_date=subscription_data["start_date"],
            renewal_date=subscription_data["renewal_date"],
            category=subscription_data["category"],
            notes=subscription_data["notes"],
            is_active=subscription_data["is_active"]
        )
        
        # Convert to model and save
        subscription_model = SubscriptionModel.from_domain(subscription)
        self.db.add(subscription_model)
        self.db.commit()
        self.db.refresh(subscription_model)
        return subscription_model.to_domain()
    
    async def find_active_by_user_id(self, user_id: UUID) -> List[Subscription]:
        """Find all active subscriptions for a user"""
        subscription_models = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.user_id == str(user_id),
            SubscriptionModel.is_active == True
        ).all()
        return [model.to_domain() for model in subscription_models]
    
    async def find_upcoming_renewals(self, user_id: UUID, days: int = 7) -> List[Subscription]:
        """Find subscriptions with upcoming renewals"""
        from datetime import date, timedelta
        target_date = date.today() + timedelta(days=days)
        
        subscription_models = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.user_id == str(user_id),
            SubscriptionModel.is_active == True,
            SubscriptionModel.renewal_date <= target_date
        ).all()
        return [model.to_domain() for model in subscription_models]
    
    async def save(self, subscription: Subscription) -> Subscription:
        """Save subscription to database"""
        subscription_model = SubscriptionModel.from_domain(subscription)
        self.db.add(subscription_model)
        self.db.commit()
        self.db.refresh(subscription_model)
        return subscription_model.to_domain()
    
    async def update(self, subscription: Subscription) -> Subscription:
        """Update subscription in database"""
        subscription_model = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.id == subscription.id
        ).first()
        if subscription_model:
            subscription_model.name = subscription.name
            subscription_model.amount = subscription.amount
            subscription_model.currency = subscription.currency
            subscription_model.billing_cycle = subscription.billing_cycle
            subscription_model.start_date = subscription.start_date
            subscription_model.renewal_date = subscription.renewal_date
            subscription_model.category = subscription.category
            subscription_model.notes = subscription.notes
            subscription_model.is_active = subscription.is_active
            subscription_model.updated_at = datetime.utcnow()
            
            self.db.commit()
            self.db.refresh(subscription_model)
            return subscription_model.to_domain()
        return subscription
    
    async def delete(self, subscription_id: UUID) -> bool:
        """Delete subscription from database"""
        subscription_model = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.id == subscription_id
        ).first()
        if subscription_model:
            self.db.delete(subscription_model)
            self.db.commit()
            return True
        return False
    
    async def find_by_category(self, user_id: UUID, category: str) -> List[Subscription]:
        """Find subscriptions by category"""
        subscription_models = self.db.query(SubscriptionModel).filter(
            SubscriptionModel.user_id == user_id,
            SubscriptionModel.category == category
        ).all()
        return [model.to_domain() for model in subscription_models]
