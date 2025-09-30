"""Payment Gateway Adapter - Infrastructure implementation of PaymentGatewayPort"""
from typing import Optional
from uuid import UUID
from domain.ports.payment_gateway_port import PaymentGatewayPort
from domain.models.payment import Payment, PaymentStatus, PaymentMethod
from infrastructure.clients.payment_gateway import StripePaymentGateway

class PaymentGatewayAdapter(PaymentGatewayPort):
    """Infrastructure implementation of PaymentGatewayPort"""
    
    def __init__(self, stripe_gateway: StripePaymentGateway):
        self._stripe_gateway = stripe_gateway
    
    async def process_payment(self, user_id: UUID, amount: float, currency: str) -> Optional[Payment]:
        """Process payment through Stripe gateway"""
        try:
            # Process payment through Stripe
            stripe_payment = await self._stripe_gateway.process_payment(user_id, amount, currency)
            
            if stripe_payment:
                # Convert Stripe payment to domain Payment
                payment = Payment(
                    id=UUID(),
                    user_id=user_id,
                    amount=amount,
                    currency=currency,
                    status=PaymentStatus(stripe_payment.get("status", "pending")),
                    payment_method=PaymentMethod.CREDIT_CARD,
                    transaction_id=stripe_payment.get("transaction_id"),
                    processed_at=stripe_payment.get("processed_at")
                )
                return payment
            return None
        except Exception:
            return None
    
    async def get_payment_status(self, payment_id: UUID) -> Optional[str]:
        """Get payment status from Stripe"""
        try:
            return await self._stripe_gateway.get_payment_status(payment_id)
        except Exception:
            return None
