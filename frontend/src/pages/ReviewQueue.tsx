import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

import { fetchDueCards, submitReview } from "../api/client";
import { FlashcardReview } from "../components/FlashcardReview";
import type { Flashcard, RatingType } from "../types";

export function ReviewQueue() {
  const [cards, setCards] = useState<Flashcard[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const navigate = useNavigate();

  useEffect(() => {
    void loadDueCards();
  }, []);

  async function loadDueCards() {
    setLoading(true);
    setError(null);
    try {
      const dueCards = await fetchDueCards();
      setCards(dueCards);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to load due cards");
    } finally {
      setLoading(false);
    }
  }

  async function handleRate(rating: RatingType) {
    if (!cards.length) {
      return;
    }
    const current = cards[0];
    setLoading(true);
    setError(null);
    try {
      await submitReview(current.id, rating);
      setCards((currentCards) => currentCards.slice(1));
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to submit review");
    } finally {
      setLoading(false);
    }
  }

  if (loading && cards.length === 0) {
    return <p>Loading due cards...</p>;
  }

  return (
    <div>
      <h1>Review Queue</h1>
      {error && <p className="error">{error}</p>}
      {!cards.length ? (
        <p>No cards are due right now.</p>
      ) : (
        <FlashcardReview
          card={cards[0]}
          loading={loading}
          onRate={handleRate}
          onEdit={() => navigate(`/cards/${cards[0].id}/edit`)}
        />
      )}
      <button onClick={() => void loadDueCards()} disabled={loading}>
        Refresh
      </button>
    </div>
  );
}
