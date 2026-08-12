"""TU PISZESZ SWÓJ KOD.

Zadanie: zamienić FAQ w wyszukiwarkę semantyczną.

Kontrakt, który musi być spełniony (na tym opierają się testy):

    engine = FaqSearch(faq_entries)      # przygotowanie, wywoływane RAZ
    results = engine.search("pytanie", top_k=3)

`search` zwraca listę słowników, od najlepszego dopasowania:

    [{"id": 3, "question": "...", "answer": "...", "score": 0.87}, ...]

Jeśli żaden wpis nie jest wystarczająco podobny do pytania, `search` zwraca
PUSTĄ LISTĘ. To najważniejsza część zadania — patrz README.
"""

from __future__ import annotations

import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

THRESHOLD = 0.65


class FaqSearch:
    def __init__(
        self,
        entries: list[dict],
        threshold: float = THRESHOLD,
    ) -> None:
        if not entries:
            raise ValueError("entries cannot be empty")

        if not -1.0 <= threshold <= 1.0:
            raise ValueError("threshold must be between -1.0 and 1.0")

        required_fields = {"id", "question", "answer"}

        for entry in entries:
            if not required_fields.issubset(entry.keys()):
                raise ValueError(
                    "Each entry must contain 'id', 'question', and 'answer' fields"
                )

            if not isinstance(entry["question"], str) or not entry["question"].strip():
                raise ValueError("Each entry must contain a non-empty question")

        ids = [entry["id"] for entry in entries]
        if len(ids) != len(set(ids)):
            raise ValueError("Entry ids must be unique")

        self.entries = entries
        self.threshold = threshold

        self.model = SentenceTransformer(MODEL_NAME)

        questions = [entry["question"] for entry in entries]

        self.embeddings = self.model.encode(
            questions,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        if not query or not query.strip():
            return []

        if top_k <= 0:
            return []

        query_embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        scores = self.embeddings @ query_embedding

        indices = np.argsort(scores)[::-1]

        results = []

        for idx in indices:
            score = float(scores[idx])

            if score < self.threshold:
                break

            entry = self.entries[idx]

            results.append(
                {
                    "id": entry["id"],
                    "question": entry["question"],
                    "answer": entry["answer"],
                    "score": score,
                }
            )

            if len(results) >= top_k:
                break

        return results