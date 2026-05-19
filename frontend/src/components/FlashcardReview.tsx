import { useState } from "react";

import type { Flashcard, RatingType } from "../types";
import { RatingControls } from "./RatingControls";

interface FlashcardReviewProps {
  card: Flashcard;
  loading?: boolean;
  onRate: (rating: RatingType) => void;
  onEdit: () => void;
}

export function FlashcardReview({ card, loading = false, onRate, onEdit }: FlashcardReviewProps) {
  const [showAnswer, setShowAnswer] = useState(false);

  return (
    <section className="card">
      <h2>Question</h2>
      <p>{card.question}</p>
      <button onClick={() => setShowAnswer((value) => !value)}>
        {showAnswer ? "Hide answer" : "Reveal answer"}
      </button>

      {showAnswer && (
        <>
          <h3>Answer</h3>
          <p>{card.answer}</p>
          <RatingControls disabled={loading} onRate={onRate} />
        </>
      )}

      <div className="card-footer">
        <small>Reviews: {card.review_count}</small>
        <button onClick={onEdit}>Edit or Flag</button>
      </div>
    </section>
  );
}
