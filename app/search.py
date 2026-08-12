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

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


class FaqSearch:
    def __init__(self, entries: list[dict]) -> None:
        self.entries = entries
        raise NotImplementedError("TODO: przygotuj embeddingi wpisów FAQ")

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        raise NotImplementedError("TODO: zwróć top_k dopasowań albo pustą listę")
