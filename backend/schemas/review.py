from datetime import datetime
from typing import Literal

from pydantic import BaseModel


RatingType = Literal["Again", "Hard", "Good", "Easy"]


class ReviewSubmitRequest(BaseModel):
    rating: RatingType


class ReviewSubmitResponse(BaseModel):
    flashcard_id: str
    rating: RatingType
    quality_score: int
    next_interval_days: int
    next_due_date: datetime
    review_count: int
    ease_factor: float
