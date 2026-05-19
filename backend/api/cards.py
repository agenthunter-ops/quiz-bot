from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from db.session import get_db
from models.flashcard import Flashcard
from schemas.flashcard import FlashcardResponse, FlashcardUpdateRequest
from services.metrics import set_due_backlog


router = APIRouter(prefix="/cards", tags=["cards"])


@router.get("/due", response_model=list[FlashcardResponse])
def list_due_cards(
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> list[FlashcardResponse]:
    now = datetime.now(timezone.utc)
    cards = db.scalars(
        select(Flashcard).where(Flashcard.due_date <= now).order_by(Flashcard.due_date.asc()).limit(limit)
    ).all()
    set_due_backlog(len(cards))
    return [FlashcardResponse.model_validate(card) for card in cards]


@router.get("/{card_id}", response_model=FlashcardResponse)
def get_card(card_id: str, db: Session = Depends(get_db)) -> FlashcardResponse:
    card = db.scalar(select(Flashcard).where(Flashcard.id == card_id))
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")
    return FlashcardResponse.model_validate(card)


@router.patch("/{card_id}", response_model=FlashcardResponse)
def update_card(card_id: str, payload: FlashcardUpdateRequest, db: Session = Depends(get_db)) -> FlashcardResponse:
    card = db.scalar(select(Flashcard).where(Flashcard.id == card_id))
    if not card:
        raise HTTPException(status_code=404, detail="Card not found")

    if payload.question is not None:
        card.question = payload.question
    if payload.answer is not None:
        card.answer = payload.answer
    if payload.is_flagged is not None:
        card.is_flagged = payload.is_flagged

    db.commit()
    db.refresh(card)
    return FlashcardResponse.model_validate(card)
