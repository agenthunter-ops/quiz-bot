from datetime import datetime, timedelta, timezone
import hashlib

from db.session import SessionLocal
from models.flashcard import Flashcard
from models.highlight import Highlight


def normalize_hash(text: str, source_url: str | None) -> str:
    value = f"{text.strip().lower()}::{(source_url or '').strip().lower()}"
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def seed() -> None:
    session = SessionLocal()
    try:
        highlight_text = "Spaced repetition improves long-term retention by reviewing material at expanding intervals."
        source_url = "https://example.com/spaced-repetition"
        highlight = Highlight(
            text=highlight_text,
            source_title="Learning Science Notes",
            source_url=source_url,
            topic="memory",
            normalized_hash=normalize_hash(highlight_text, source_url),
        )
        session.add(highlight)
        session.flush()

        card = Flashcard(
            highlight_id=highlight.id,
            question="What is the key benefit of spaced repetition?",
            answer="It improves long-term retention by reviewing information at increasing intervals.",
            review_count=0,
            interval_days=1,
            ease_factor=2.5,
            due_date=datetime.now(timezone.utc) + timedelta(days=1),
        )
        session.add(card)
        session.commit()
    finally:
        session.close()


if __name__ == "__main__":
    seed()
