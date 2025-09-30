from fastapi import Depends
from sqlalchemy.orm import Session
from infrastructure.database.connection import get_db
from infrastructure.repositories.sqlalchemy.user_repository import SQLAlchemyUserRepository
from infrastructure.repositories.sqlalchemy.subscription_repository import SQLAlchemySubscriptionRepository
from infrastructure.repositories.sqlalchemy.notification_repository import SQLAlchemyNotificationRepository
from infrastructure.adapters.notification_service_adapter import NotificationServiceAdapter
from infrastructure.adapters.payment_gateway_adapter import PaymentGatewayAdapter
from infrastructure.clients.email_client import EmailClient
from infrastructure.clients.sms_client import SMSClient
from infrastructure.clients.payment_gateway import StripePaymentGateway
from application.services.user.auth_service import AuthService
from application.services.user.user_service import UserService
from application.services.subscription.subscription_service import SubscriptionService
from application.services.notification.notification_service import NotificationService
from application.use_cases.user_use_case import UserUseCase
from application.use_cases.payment_use_cases import PaymentUseCases
from domain.ports.user_repository_port import UserRepositoryPort
from domain.ports.subscription_repository_port import SubscriptionRepositoryPort
from domain.ports.notification_repository_port import NotificationRepositoryPort
from domain.ports.notification_service_port import NotificationServicePort
from domain.ports.payment_gateway_port import PaymentGatewayPort

def get_user_repository(db: Session = Depends(get_db)) -> UserRepositoryPort:
    """Get user repository dependency"""
    return SQLAlchemyUserRepository(db)

def get_subscription_repository(db: Session = Depends(get_db)) -> SubscriptionRepositoryPort:
    """Get subscription repository dependency"""
    return SQLAlchemySubscriptionRepository(db)

def get_auth_service(user_repository: UserRepositoryPort = Depends(get_user_repository)) -> AuthService:
    """Get auth service dependency"""
    return AuthService(user_repository)

def get_user_service(user_repository: UserRepositoryPort = Depends(get_user_repository)) -> UserService:
    """Get user service dependency"""
    return UserService(user_repository)

def get_subscription_service(
    subscription_repository: SubscriptionRepositoryPort = Depends(get_subscription_repository)
) -> SubscriptionService:
    """Get subscription service dependency"""
    return SubscriptionService(subscription_repository)

def get_notification_repository(db: Session = Depends(get_db)) -> NotificationRepositoryPort:
    """Get notification repository dependency"""
    return SQLAlchemyNotificationRepository(db)

def get_email_client() -> EmailClient:
    """Get email client dependency"""
    return EmailClient()

def get_sms_client() -> SMSClient:
    """Get SMS client dependency"""
    return SMSClient()

def get_stripe_gateway() -> StripePaymentGateway:
    """Get Stripe payment gateway dependency"""
    return StripePaymentGateway()

def get_notification_service(
    email_client: EmailClient = Depends(get_email_client),
    sms_client: SMSClient = Depends(get_sms_client),
    notification_repository: NotificationRepositoryPort = Depends(get_notification_repository)
) -> NotificationServicePort:
    """Get notification service dependency"""
    return NotificationServiceAdapter(email_client, sms_client, notification_repository)

def get_payment_gateway(
    stripe_gateway: StripePaymentGateway = Depends(get_stripe_gateway)
) -> PaymentGatewayPort:
    """Get payment gateway dependency"""
    return PaymentGatewayAdapter(stripe_gateway)

def get_notification_service_app(
    notification_port: NotificationServicePort = Depends(get_notification_service)
) -> NotificationService:
    """Get notification service dependency"""
    return NotificationService(notification_port)

def get_user_use_case(
    user_service: UserService = Depends(get_user_service)
) -> UserUseCase:
    """Get user use case dependency"""
    return UserUseCase(user_service)

def get_payment_use_cases(
    payment_gateway: PaymentGatewayPort = Depends(get_payment_gateway),
    subscription_repository: SubscriptionRepositoryPort = Depends(get_subscription_repository)
) -> PaymentUseCases:
    """Get payment use cases dependency"""
    return PaymentUseCases(payment_gateway, subscription_repository)