from datetime import datetime, timedelta, timezone
import logging
import time

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from db.session import get_db
from models.flashcard import Flashcard
from models.highlight import Highlight
from schemas.highlight import HighlightCreateRequest, HighlightResponse
from services.hash_utils import normalized_highlight_hash
from services.llm_generator import generate_cards_from_highlight
from services.metrics import record_generation_latency
from services.safety import sanitize_highlight_text


router = APIRouter(prefix="/highlights", tags=["highlights"])
logger = logging.getLogger(__name__)


@router.post("", response_model=HighlightResponse, status_code=status.HTTP_201_CREATED)
def create_highlight(payload: HighlightCreateRequest, db: Session = Depends(get_db)) -> HighlightResponse:
    safe_text = sanitize_highlight_text(payload.text)
    if len(safe_text) < 20:
        raise HTTPException(status_code=422, detail="Highlight text is too short after sanitization")

    item_hash = normalized_highlight_hash(safe_text, payload.source_url)

    existing = db.scalar(
        select(Highlight)
        .options(selectinload(Highlight.cards))
        .where(Highlight.normalized_hash == item_hash)
        .order_by(Highlight.created_at.desc())
    )
    if existing and existing.cards:
        response = HighlightResponse.model_validate(existing)
        response.from_cache = True
        return response

    highlight = Highlight(
        text=safe_text,
        source_title=payload.source_title,
        source_url=payload.source_url,
        topic=payload.topic,
        normalized_hash=item_hash,
    )
    db.add(highlight)
    db.flush()

    started = time.perf_counter()
    generated_cards = generate_cards_from_highlight(safe_text, payload.cards_to_generate)
    elapsed_ms = (time.perf_counter() - started) * 1000
    record_generation_latency(elapsed_ms)
    logger.info("Generated %s cards in %.2f ms", len(generated_cards), elapsed_ms)
    initial_due = datetime.now(timezone.utc) + timedelta(days=1)
    for card in generated_cards:
        db.add(
            Flashcard(
                highlight_id=highlight.id,
                question=card.question,
                answer=card.answer,
                interval_days=1,
                due_date=initial_due,
                ease_factor=2.5,
                review_count=0,
            )
        )

    db.commit()
    db.refresh(highlight)
    highlight = db.scalar(select(Highlight).options(selectinload(Highlight.cards)).where(Highlight.id == highlight.id))
    return HighlightResponse.model_validate(highlight)


@router.get("/{highlight_id}", response_model=HighlightResponse)
def get_highlight(highlight_id: str, db: Session = Depends(get_db)) -> HighlightResponse:
    highlight = db.scalar(select(Highlight).options(selectinload(Highlight.cards)).where(Highlight.id == highlight_id))
    if not highlight:
        raise HTTPException(status_code=404, detail="Highlight not found")
    return HighlightResponse.model_validate(highlight)
