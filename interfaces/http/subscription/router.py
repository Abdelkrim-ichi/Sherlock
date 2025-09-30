from fastapi import APIRouter, Depends, status
from interfaces.http.auth.schemas import CurrentUser
from interfaces.http.shared.dependencies import get_current_user
from interfaces.http.subscription import controllers
from interfaces.http.subscription.schemas import (
    SubscriptionCreateRequest,
    SubscriptionUpdateRequest,
    SubscriptionResponse
)
from api.dependencies.di import get_subscription_service
from application.services.subscription.subscription_service import SubscriptionService

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])

@router.post("/", response_model=SubscriptionResponse, status_code=status.HTTP_201_CREATED)
async def create_subscription(
    request: SubscriptionCreateRequest,
    current_user: CurrentUser = Depends(get_current_user),
    subscription_service: SubscriptionService = Depends(get_subscription_service)
):
    return await controllers.create_subscription(request, current_user.id, subscription_service)

@router.get("/", response_model=list[SubscriptionResponse])
async def get_subscriptions(
    current_user: CurrentUser = Depends(get_current_user),
    subscription_service: SubscriptionService = Depends(get_subscription_service)
):
    return await controllers.get_subscriptions(current_user.id, subscription_service)

@router.get("/upcoming", response_model=list[SubscriptionResponse])
async def get_upcoming_renewals(
    days: int = 7,
    current_user: CurrentUser = Depends(get_current_user),
    subscription_service: SubscriptionService = Depends(get_subscription_service)
):
    return await controllers.get_upcoming_renewals(current_user.id, days, subscription_service)
