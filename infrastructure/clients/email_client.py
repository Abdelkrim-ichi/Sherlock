import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.infrastructure.config.settings import get_settings

class EmailClient:
    def __init__(self):
        self._settings = get_settings()

    async def send(self, to_email: str, subject: str, body: str) -> bool:
        if not all([self._settings.SMTP_HOST, self._settings.SMTP_PORT, 
                   self._settings.SMTP_USER, self._settings.SMTP_PASSWORD]):
            return False

        message = MIMEMultipart()
        message['From'] = self._settings.EMAIL_FROM
        message['To'] = to_email
        message['Subject'] = subject
        message.attach(MIMEText(body, 'plain'))

        try:
            with smtplib.SMTP(self._settings.SMTP_HOST, self._settings.SMTP_PORT) as server:
                server.starttls()
                server.login(self._settings.SMTP_USER, self._settings.SMTP_PASSWORD)
                server.send_message(message)
            return True
        except Exception:
            return False
