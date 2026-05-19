from fastapi import APIRouter

from api.cards import router as cards_router
from api.health import router as health_router
from api.highlights import router as highlights_router
from api.metrics import router as metrics_router
from api.reviews import router as reviews_router


api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(highlights_router)
api_router.include_router(cards_router)
api_router.include_router(reviews_router)
api_router.include_router(metrics_router)
