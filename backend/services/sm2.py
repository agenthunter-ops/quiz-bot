from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


RATING_TO_QUALITY = {
    "Again": 1,
    "Hard": 3,
    "Good": 4,
    "Easy": 5,
}


@dataclass
class Sm2Result:
    quality_score: int
    next_interval_days: int
    next_ease_factor: float
    next_due_date: datetime


def schedule_next_review(
    *,
    rating: str,
    review_count: int,
    interval_days: int,
    ease_factor: float,
    now: datetime | None = None,
) -> Sm2Result:
    if rating not in RATING_TO_QUALITY:
        raise ValueError(f"Unsupported rating: {rating}")

    quality = RATING_TO_QUALITY[rating]
    now = now or datetime.now(timezone.utc)

    if quality < 3:
        next_interval = 1
    elif review_count == 0:
        next_interval = 1
    elif review_count == 1:
        next_interval = 6
    else:
        next_interval = max(1, round(interval_days * ease_factor))

    delta = 5 - quality
    next_ease = max(1.3, ease_factor + (0.1 - delta * (0.08 + delta * 0.02)))
    next_due = now + timedelta(days=next_interval)

    return Sm2Result(
        quality_score=quality,
        next_interval_days=next_interval,
        next_ease_factor=round(next_ease, 2),
        next_due_date=next_due,
    )
