from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
from app.infrastructure.config.settings import get_settings

def add_cors_middleware(app):
    settings = get_settings()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

async def log_requests(request: Request, call_next):
    response = await call_next(request)
    # Add logging logic here
    return response
