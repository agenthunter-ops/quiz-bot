import type { Flashcard, RatingType, ReviewResponse } from "../types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {})
    },
    ...init
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(errorText || `Request failed: ${response.status}`);
  }

  return (await response.json()) as T;
}

export async function fetchDueCards(): Promise<Flashcard[]> {
  return request<Flashcard[]>("/cards/due");
}

export async function fetchCard(cardId: string): Promise<Flashcard> {
  return request<Flashcard>(`/cards/${cardId}`);
}

export async function submitReview(cardId: string, rating: RatingType): Promise<ReviewResponse> {
  return request<ReviewResponse>(`/cards/${cardId}/review`, {
    method: "POST",
    body: JSON.stringify({ rating })
  });
}

export async function updateCard(
  cardId: string,
  payload: Partial<Pick<Flashcard, "question" | "answer" | "is_flagged">>
): Promise<Flashcard> {
  return request<Flashcard>(`/cards/${cardId}`, {
    method: "PATCH",
    body: JSON.stringify(payload)
  });
}
