import json
from dataclasses import dataclass

from openai import OpenAI

from config import get_settings


@dataclass
class GeneratedCard:
    question: str
    answer: str


def _fallback_cards(text: str, count: int) -> list[GeneratedCard]:
    snippet = text.strip().split(".")[0][:220]
    question = f"What is the key idea in this highlight: '{snippet}'?"
    answer = snippet
    return [GeneratedCard(question=question, answer=answer) for _ in range(count)]


def generate_cards_from_highlight(text: str, count: int = 1) -> list[GeneratedCard]:
    settings = get_settings()
    if not settings.openai_api_key:
        return _fallback_cards(text, count)

    prompt = (
        "You are generating flashcards from learner highlights.\n"
        "Return valid JSON with this shape only: "
        '{"cards":[{"question":"...","answer":"..."}]}.\n'
        f"Generate exactly {count} concise cards. Avoid trivia. Highlight text:\n{text}"
    )

    client = OpenAI(api_key=settings.openai_api_key)
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    content = response.choices[0].message.content or ""

    try:
        parsed = json.loads(content)
        cards = parsed.get("cards", [])
        cleaned = []
        for item in cards[:count]:
            question = str(item.get("question", "")).strip()
            answer = str(item.get("answer", "")).strip()
            if question and answer:
                cleaned.append(GeneratedCard(question=question, answer=answer))
        if cleaned:
            return cleaned
    except json.JSONDecodeError:
        pass

    return _fallback_cards(text, count)
