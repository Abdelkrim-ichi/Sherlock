from typing import Optional
from uuid import UUID
from stripe import StripeClient
from app.domain.models.payment import Payment, PaymentStatus
from app.infrastructure.config.settings import get_settings

class StripePaymentGateway:
    def __init__(self):
        self._settings = get_settings()
        self._client = StripeClient(api_key=self._settings.STRIPE_SECRET_KEY)

    async def process_payment(self, user_id: UUID, amount: float, currency: str) -> Optional[Payment]:
        try:
            payment_intent = self._client.PaymentIntent.create(
                amount=int(amount * 100),  # Convert to cents
                currency=currency.lower(),
                metadata={"user_id": str(user_id)}
            )
            return Payment(
                id=UUID(payment_intent.id),
                user_id=user_id,
                amount=amount,
                currency=currency,
                status=PaymentStatus.PENDING,
                method="credit_card"
            )
        except Exception:
            return None

    async def get_payment_status(self, payment_id: UUID) -> Optional[str]:
        try:
            payment_intent = self._client.PaymentIntent.retrieve(str(payment_id))
            return payment_intent.status
        except Exception:
            return None
