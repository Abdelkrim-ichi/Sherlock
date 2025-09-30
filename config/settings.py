# app/config/settings.py

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Configuration centralisée de l'application.
    Chargée via variables d'environnement.
    """

    # Base de données
    # PostgreSQL (commented out)
    # database_url: str = "postgresql+asyncpg://user:password@db:5432/app_db"
    
    # MySQL configuration (root user, no password)
    database_url: str = "mysql+pymysql://root@localhost:3306/subscription_sherlock"

    # Authentification
    jwt_secret: str = "supersecretkey"

    # Email (SMTP)
    smtp_host: str = "smtp.mailtrap.io"
    smtp_port: int = 587
    smtp_user: str = "user"
    smtp_password: str = "pass"
    email_sender: str = "noreply@example.com"

    # Stripe
    stripe_secret_key: str = "sk_test_xxx"

    def stripe_plan_price_id(self, plan_name: str) -> Optional[str]:
        """
        Mapping local des plans tarifaires à leurs IDs Stripe.
        """
        mapping = {
            "basic": "price_123",
            "pro": "price_456"
        }
        return mapping.get(plan_name)

    class Config:
        env_file = ".env"


settings = Settings()
