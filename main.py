from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from interfaces.http.auth.router import router as auth_router
from interfaces.http.user.router import router as user_router
from interfaces.http.subscription.router import router as subscription_router
from infrastructure.database.connection import init_db
# Import all models to ensure they're registered with SQLAlchemy
from infrastructure.database.models import user_model, subscription_model, payment_model, notification_model
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Subscription Sherlock",
    description="SaaS de gestion d'abonnements",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    try:
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise

# Include routers
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(subscription_router)

@app.get("/")
async def root():
    return {"message": "Subscription Sherlock API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Subscription Sherlock is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",  # Use string format for auto-reload
        host="0.0.0.0",
        port=8000,
        reload=True,  # Enable auto-reload
        reload_dirs=["./"]  # Watch current directory for changes
    )
