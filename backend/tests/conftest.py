import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from db.base import Base
from db.session import get_db
from main import app

# Ensure model metadata is registered.
from models import flashcard, highlight, review_event  # noqa: F401


engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def clean_db():
    db = TestingSessionLocal()
    db.execute(review_event.ReviewEvent.__table__.delete())
    db.execute(flashcard.Flashcard.__table__.delete())
    db.execute(highlight.Highlight.__table__.delete())
    db.commit()
    db.close()
    yield


@pytest.fixture()
def client():
    return TestClient(app)
