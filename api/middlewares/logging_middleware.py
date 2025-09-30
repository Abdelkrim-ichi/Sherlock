# app/api/middlewares/logging_middleware.py

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
import logging

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware pour logguer toutes les requêtes entrantes.
    """

    async def dispatch(self, request: Request, call_next):
        logger.info(f"📥 {request.method} {request.url}")
        response = await call_next(request)
        logger.info(f"📤 {response.status_code} {request.method} {request.url}")
        return response
