from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from schemas.flashcard import FlashcardResponse


class HighlightCreateRequest(BaseModel):
    text: str = Field(min_length=20, max_length=3000)
    source_title: str | None = Field(default=None, max_length=255)
    source_url: str | None = Field(default=None, max_length=500)
    topic: str | None = Field(default=None, max_length=100)
    cards_to_generate: int = Field(default=1, ge=1, le=3)


class HighlightResponse(BaseModel):
    id: str
    text: str
    source_title: str | None
    source_url: str | None
    topic: str | None
    created_at: datetime
    cards: list[FlashcardResponse]
    from_cache: bool = False

    model_config = ConfigDict(from_attributes=True)
