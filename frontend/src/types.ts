export type RatingType = "Again" | "Hard" | "Good" | "Easy";

export interface Flashcard {
  id: string;
  highlight_id: string;
  question: string;
  answer: string;
  is_flagged: boolean;
  review_count: number;
  interval_days: number;
  ease_factor: number;
  due_date: string;
}

export interface ReviewResponse {
  flashcard_id: string;
  rating: RatingType;
  quality_score: number;
  next_interval_days: number;
  next_due_date: string;
  review_count: number;
  ease_factor: number;
}
