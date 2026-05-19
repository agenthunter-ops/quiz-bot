from datetime import datetime

from pydantic import BaseModel, ConfigDict


class FlashcardResponse(BaseModel):
    id: str
    highlight_id: str
    question: str
    answer: str
    is_flagged: bool
    review_count: int
    interval_days: int
    ease_factor: float
    due_date: datetime

    model_config = ConfigDict(from_attributes=True)


class FlashcardUpdateRequest(BaseModel):
    question: str | None = None
    answer: str | None = None
    is_flagged: bool | None = None
