from celery.utils.log import get_task_logger

from config import get_settings
from db.session import SessionLocal
from services.notifications import collect_due_summary, send_due_summary_email
from workers.celery_app import celery_app


logger = get_task_logger(__name__)


@celery_app.task(name="workers.tasks.send_daily_due_summary")
def send_daily_due_summary() -> dict[str, int]:
    settings = get_settings()
    session = SessionLocal()
    try:
        summary = collect_due_summary(session)
        # For MVP we send one aggregate digest address.
        send_due_summary_email(settings.notification_sender_email, summary)
        logger.info("Sent due summary for %s cards", summary.due_count)
        return {"due_count": summary.due_count}
    finally:
        session.close()
