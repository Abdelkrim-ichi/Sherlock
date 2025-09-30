from typing import Optional
from uuid import UUID
from config.settings import settings

class StripePaymentGateway:
    def __init__(self):
        self._stripe_secret_key = getattr(settings, 'stripe_secret_key', None)
        self._client = None
        
        # Only initialize Stripe if key is available
        if self._stripe_secret_key:
            try:
                import stripe
                stripe.api_key = self._stripe_secret_key
                self._client = stripe
            except ImportError:
                print("Warning: Stripe not installed. Payment processing will be mocked.")

    async def process_payment(self, user_id: UUID, amount: float, currency: str) -> Optional[dict]:
        """Process payment through Stripe or return mock data"""
        if not self._client:
            # Return mock payment data
            return {
                "id": f"pi_mock_{user_id}",
                "status": "succeeded",
                "transaction_id": f"txn_mock_{user_id}",
                "processed_at": "2024-01-01T00:00:00Z"
            }
        
        try:
            payment_intent = self._client.PaymentIntent.create(
                amount=int(amount * 100),  # Convert to cents
                currency=currency.lower(),
                metadata={"user_id": str(user_id)}
            )
            return {
                "id": payment_intent.id,
                "status": payment_intent.status,
                "transaction_id": payment_intent.id,
                "processed_at": "2024-01-01T00:00:00Z"
            }
        except Exception:
            return None

    async def get_payment_status(self, payment_id: UUID) -> Optional[str]:
        """Get payment status from Stripe or return mock status"""
        if not self._client:
            return "succeeded"  # Mock status
        
        try:
            payment_intent = self._client.PaymentIntent.retrieve(str(payment_id))
            return payment_intent.status
        except Exception:
            return None
