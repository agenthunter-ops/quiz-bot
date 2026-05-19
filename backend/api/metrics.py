from fastapi import APIRouter

from services.metrics import get_metrics_snapshot


router = APIRouter(prefix="/metrics", tags=["metrics"])


@router.get("")
def get_metrics() -> dict[str, float]:
    return get_metrics_snapshot()
