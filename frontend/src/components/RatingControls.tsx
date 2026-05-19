import type { RatingType } from "../types";

interface RatingControlsProps {
  disabled?: boolean;
  onRate: (rating: RatingType) => void;
}

const RATINGS: RatingType[] = ["Again", "Hard", "Good", "Easy"];

export function RatingControls({ disabled = false, onRate }: RatingControlsProps) {
  return (
    <div className="rating-controls">
      {RATINGS.map((rating) => (
        <button key={rating} disabled={disabled} onClick={() => onRate(rating)}>
          {rating}
        </button>
      ))}
    </div>
  );
}
