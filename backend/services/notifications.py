from dataclasses import dataclass
from datetime import datetime, timezone
import smtplib
from email.message import EmailMessage

from sqlalchemy import select
from sqlalchemy.orm import Session

from config import get_settings
from models.flashcard import Flashcard


@dataclass
class DueSummary:
    due_count: int
    generated_at: datetime


def collect_due_summary(db: Session) -> DueSummary:
    now = datetime.now(timezone.utc)
    due_cards = db.scalars(select(Flashcard.id).where(Flashcard.due_date <= now)).all()
    return DueSummary(due_count=len(due_cards), generated_at=now)


def send_due_summary_email(recipient: str, summary: DueSummary) -> None:
    settings = get_settings()
    if not recipient:
        return

    message = EmailMessage()
    message["Subject"] = "Quiz Bot: Daily due card summary"
    message["From"] = settings.notification_sender_email
    message["To"] = recipient
    message.set_content(
        f"You have {summary.due_count} due flashcards as of {summary.generated_at.isoformat()}."
    )

    with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as smtp:
        smtp.send_message(message)
