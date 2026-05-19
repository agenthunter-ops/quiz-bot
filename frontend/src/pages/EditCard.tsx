import { FormEvent, useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";

import { fetchCard, updateCard } from "../api/client";
import type { Flashcard } from "../types";

export function EditCard() {
  const { cardId } = useParams<{ cardId: string }>();
  const [card, setCard] = useState<Flashcard | null>(null);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [isFlagged, setIsFlagged] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const navigate = useNavigate();

  useEffect(() => {
    void loadCard();
  }, [cardId]);

  async function loadCard() {
    if (!cardId) {
      setError("Missing card id");
      return;
    }
    setLoading(true);
    setError(null);
    try {
      const match = await fetchCard(cardId);
      setCard(match);
      setQuestion(match.question);
      setAnswer(match.answer);
      setIsFlagged(match.is_flagged);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to load card");
    } finally {
      setLoading(false);
    }
  }

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!cardId) {
      return;
    }
    setLoading(true);
    setError(null);
    try {
      await updateCard(cardId, { question, answer, is_flagged: isFlagged });
      navigate("/review");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to update card");
    } finally {
      setLoading(false);
    }
  }

  if (loading && !card) {
    return <p>Loading card...</p>;
  }

  return (
    <div>
      <h1>Edit Card</h1>
      {error && <p className="error">{error}</p>}
      {card && (
        <form onSubmit={onSubmit} className="card-form">
          <label>
            Question
            <textarea value={question} onChange={(event) => setQuestion(event.target.value)} rows={4} required />
          </label>
          <label>
            Answer
            <textarea value={answer} onChange={(event) => setAnswer(event.target.value)} rows={6} required />
          </label>
          <label className="checkbox">
            <input type="checkbox" checked={isFlagged} onChange={(event) => setIsFlagged(event.target.checked)} />
            Flag this card for quality review
          </label>
          <button type="submit" disabled={loading}>
            Save
          </button>
        </form>
      )}
      <Link to="/review">Back to review queue</Link>
    </div>
  );
}
