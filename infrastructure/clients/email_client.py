import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Optional
from uuid import UUID
from config.settings import settings

class EmailClient:
    def __init__(self):
        self._smtp_host = getattr(settings, 'smtp_host', None)
        self._smtp_port = getattr(settings, 'smtp_port', None)
        self._smtp_user = getattr(settings, 'smtp_user', None)
        self._smtp_password = getattr(settings, 'smtp_password', None)
        self._email_from = getattr(settings, 'email_from', None)

    async def send(self, to_email: str, subject: str, body: str) -> bool:
        if not all([self._smtp_host, self._smtp_port, self._smtp_user, self._smtp_password]):
            return False

        message = MIMEMultipart()
        message['From'] = self._email_from or "noreply@subscriptionsherlock.com"
        message['To'] = to_email
        message['Subject'] = subject
        message.attach(MIMEText(body, 'plain'))

        try:
            with smtplib.SMTP(self._smtp_host, self._smtp_port) as server:
                server.starttls()
                server.login(self._smtp_user, self._smtp_password)
                server.send_message(message)
            return True
        except Exception:
            return False

    async def send_email(self, user_id: UUID, message: str) -> bool:
        """Send email notification to user"""
        return await self.send(f"user{user_id}@example.com", "Notification", message)
