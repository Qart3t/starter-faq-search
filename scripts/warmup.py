"""Pobiera model embeddingowy do lokalnego cache'u.

Uruchom TO PRZED włączeniem stopera — pobranie modelu (~90 MB) nie wchodzi
w 90 minut zadania.

    python scripts/warmup.py
"""

from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

if __name__ == "__main__":
    print(f"Pobieram {MODEL_NAME} ...")
    model = SentenceTransformer(MODEL_NAME)
    v = model.encode(["test rozgrzewkowy"])
    print(f"OK. Wymiar embeddingu: {v.shape[1]}")
