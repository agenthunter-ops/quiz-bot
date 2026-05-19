# Knowledge Retention Quiz Bot

Knowledge retention system that converts highlights into quiz cards and schedules reviews with spaced repetition.

## Stack

- Backend: FastAPI, SQLAlchemy, PostgreSQL, Celery, Redis
- Frontend: React + Vite + TypeScript
- Migrations: Alembic

## Local development

1. Start dependencies:
   - `docker compose up -d`
2. Backend setup:
   - `cd backend`
   - `python -m venv .venv`
   - `.venv\\Scripts\\activate`
   - `pip install -r requirements.txt`
   - `copy .env.example .env`
   - `alembic upgrade head`
   - `uvicorn main:app --reload`
3. Frontend setup:
   - `cd frontend`
   - `npm install`
   - `set VITE_API_BASE_URL=http://localhost:8000/api`
   - `npm run dev`

## Background workers

- Worker: `celery -A workers.celery_app.celery_app worker --loglevel=info`
- Scheduler: `celery -A workers.celery_app.celery_app beat --loglevel=info`

## Run tests

- `cd backend`
- `pytest`
