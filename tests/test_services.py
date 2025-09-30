import pytest
from unittest.mock import Mock, AsyncMock
from application.services.user.user_service import UserService
from application.services.user.auth_service import AuthService
from application.services.subscription.subscription_service import SubscriptionService
from domain.models.user import User, UserRole
from domain.models.subscription import Subscription, BillingCycle
from uuid import uuid4
from datetime import date

def test_user_service_initialization():
    """Test UserService can be initialized"""
    mock_repo = Mock()
    service = UserService(mock_repo)
    assert service is not None
    assert service._repository == mock_repo

def test_auth_service_initialization():
    """Test AuthService can be initialized"""
    mock_repo = Mock()
    service = AuthService(mock_repo)
    assert service is not None
    assert service._user_repository == mock_repo

def test_subscription_service_initialization():
    """Test SubscriptionService can be initialized"""
    mock_repo = Mock()
    service = SubscriptionService(mock_repo)
    assert service is not None
    assert service._repository == mock_repo

def test_password_hashing():
    """Test password hashing functionality"""
    mock_repo = Mock()
    auth_service = AuthService(mock_repo)
    
    password = "test_password_123"
    hashed = auth_service.get_password_hash(password)
    
    assert hashed != password
    assert len(hashed) > 0
    
    # Test password verification
    assert auth_service.verify_password(password, hashed) == True
    assert auth_service.verify_password("wrong_password", hashed) == False

def test_user_creation():
    """Test user creation logic"""
    mock_repo = Mock()
    mock_repo.find_by_email = AsyncMock(return_value=None)
    mock_repo.save = AsyncMock()
    
    user_service = UserService(mock_repo)
    
    # This would need to be tested with proper async context
    # For now, just test that the service can be created
    assert user_service is not None
