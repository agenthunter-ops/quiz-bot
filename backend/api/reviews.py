from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from db.session import get_db
from models.flashcard import Flashcard
from models.review_event import ReviewEvent
from schemas.review import ReviewSubmitRequest, ReviewSubmitResponse
from services.metrics import record_review_submission
from services.sm2 import schedule_next_review


router = APIRouter(prefix="/cards", tags=["reviews"])


@router.post("/{card_id}/review", response_model=ReviewSubmitResponse)
def submit_review(card_id: str, payload: ReviewSubmitRequest, db: Session = Depends(get_db)) -> ReviewSubmitResponse:
    card = db.scalar(select(Flashcard).where(Flashcard.id == card_id))
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")

    scheduled = schedule_next_review(
        rating=payload.rating,
        review_count=card.review_count,
        interval_days=card.interval_days,
        ease_factor=card.ease_factor,
    )

    card.review_count += 1
    card.interval_days = scheduled.next_interval_days
    card.ease_factor = scheduled.next_ease_factor
    card.due_date = scheduled.next_due_date

    event = ReviewEvent(
        flashcard_id=card.id,
        rating=payload.rating,
        quality_score=scheduled.quality_score,
        next_interval_days=scheduled.next_interval_days,
        next_due_date=scheduled.next_due_date,
    )
    db.add(event)
    db.commit()
    record_review_submission()

    return ReviewSubmitResponse(
        flashcard_id=card.id,
        rating=payload.rating,
        quality_score=scheduled.quality_score,
        next_interval_days=scheduled.next_interval_days,
        next_due_date=scheduled.next_due_date,
        review_count=card.review_count,
        ease_factor=card.ease_factor,
    )
