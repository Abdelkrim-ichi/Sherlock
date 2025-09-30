import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from infrastructure.database.connection import Base
from infrastructure.database.models.user_model import UserModel
from infrastructure.database.models.subscription_model import SubscriptionModel
from infrastructure.database.models.payment_model import PaymentModel
from infrastructure.database.models.notification_model import NotificationModel

def test_database_models():
    """Test that database models can be imported and instantiated"""
    # Test UserModel
    user = UserModel()
    assert user is not None
    
    # Test SubscriptionModel
    subscription = SubscriptionModel()
    assert subscription is not None
    
    # Test PaymentModel
    payment = PaymentModel()
    assert payment is not None
    
    # Test NotificationModel
    notification = NotificationModel()
    assert notification is not None

def test_model_relationships():
    """Test that model relationships are properly defined"""
    # Test that models have proper relationships
    assert hasattr(UserModel, 'subscriptions')
    assert hasattr(UserModel, 'payments')
    assert hasattr(UserModel, 'notifications')
    assert hasattr(SubscriptionModel, 'user')
    assert hasattr(SubscriptionModel, 'payments')
    assert hasattr(PaymentModel, 'user')
    assert hasattr(PaymentModel, 'subscription')
    assert hasattr(NotificationModel, 'user')
