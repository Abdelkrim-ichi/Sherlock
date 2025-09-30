from uuid import UUID
from domain.ports.payment_gateway_port import PaymentGatewayPort
from domain.ports.subscription_repository_port import SubscriptionRepositoryPort

class PaymentUseCases:
    def __init__(self, 
                 payment_gateway: PaymentGatewayPort,
                 subscription_repo: SubscriptionRepositoryPort):
        self._gateway = payment_gateway
        self._sub_repo = subscription_repo

    async def process_subscription_payment(self, user_id: UUID, subscription_id: UUID):
        subscription = await self._sub_repo.find_by_id(subscription_id, user_id)
        if not subscription:
            raise SubscriptionNotFoundError()
        
        payment = await self._gateway.process_payment(
            user_id=user_id,
            amount=subscription.amount,
            currency=subscription.currency
        )
        
        if not payment:
            raise PaymentProcessingError()
        
        return payment
