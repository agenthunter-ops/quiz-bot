from celery import Celery

from config import get_settings


settings = get_settings()

celery_app = Celery(
    "quiz_bot_workers",
    broker=settings.redis_url,
    backend=settings.redis_url,
)

celery_app.conf.beat_schedule = {
    "daily-due-summary": {
        "task": "workers.tasks.send_daily_due_summary",
        "schedule": 60 * 60 * 24,
    }
}

celery_app.conf.timezone = "UTC"
