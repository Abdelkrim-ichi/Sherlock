from fastapi import Depends, HTTPException
from application.services.subscription.subscription_service import SubscriptionService
from application.dtos.subscription_dto import SubscriptionCreateDto, SubscriptionUpdateDto
from interfaces.http.subscription.schemas import (
    SubscriptionCreateRequest,
    SubscriptionUpdateRequest,
    SubscriptionResponse
)
from interfaces.http.auth.schemas import CurrentUser

async def create_subscription(
    request: SubscriptionCreateRequest,
    user_id: str,
    service: SubscriptionService
) -> SubscriptionResponse:
    # Create SubscriptionCreateDto from request
    subscription_dto = SubscriptionCreateDto(
        name=request.name,
        amount=request.amount,
        currency=request.currency,
        billing_cycle=request.billing_cycle,
        start_date=request.start_date,
        renewal_date=request.renewal_date,
        category=request.category,
        notes=request.notes
    )
    subscription = await service.create_subscription(user_id, subscription_dto)
    return SubscriptionResponse.from_domain(subscription)

async def get_subscriptions(
    user_id: str,
    service: SubscriptionService
) -> list[SubscriptionResponse]:
    subscriptions = await service.get_user_subscriptions(user_id)
    return [SubscriptionResponse.from_domain(sub) for sub in subscriptions]

async def get_upcoming_renewals(
    user_id: str,
    days: int,
    service: SubscriptionService
) -> list[SubscriptionResponse]:
    subscriptions = await service.get_upcoming_renewals(user_id, days)
    return [SubscriptionResponse.from_domain(sub) for sub in subscriptions]
