from fastapi import APIRouter
from ai_digital_twin.api import health

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
