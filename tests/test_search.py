"""Testy, które muszą przechodzić. Nie zmieniaj ich.

Możesz — i warto — dopisać własne w osobnym pliku.
"""

import json
from pathlib import Path

import pytest

from app.search import FaqSearch

ROOT = Path(__file__).resolve().parent.parent
FAQ = json.loads((ROOT / "data" / "faq.json").read_text(encoding="utf-8"))
PROBES = json.loads((ROOT / "data" / "probes.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def engine():
    return FaqSearch(FAQ)


def test_kontrakt_wyniku(engine):
    """Kształt odpowiedzi, sortowanie i respektowanie top_k."""
    results = engine.search("jak zamowic nowy toner", top_k=3)
    assert results, "dla pytania wprost z bazy powinno coś znaleźć"
    assert len(results) <= 3
    assert all({"id", "question", "answer", "score"} <= set(r) for r in results)
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True), "wyniki muszą być posortowane malejąco"


def test_top_k_jest_respektowane(engine):
    assert len(engine.search("jak zamowic nowy toner", top_k=1)) == 1


def test_trafnosc_na_probkach(engine):
    """SEDNO ZADANIA.

    W data/probes.json jest 12 zapytań. Osiem ma odpowiedź w bazie —
    dla nich oczekujemy właściwego wpisu na pierwszym miejscu. Cztery NIE MAJĄ
    odpowiedzi w bazie — dla nich oczekujemy pustej listy.

    Wymagamy 10 z 12 trafień, w tym co najmniej 3 z 4 poprawnych odmów.
    Zapas jest celowy: nie chodzi o wyśrubowanie wyniku, tylko o to, żeby próg
    był dobrany do danych, a nie wpisany na czuja.
    """
    trafione, odmowy_ok, raport = 0, 0, []

    for p in PROBES:
        results = engine.search(p["query"], top_k=3)
        top = results[0]["id"] if results else None

        if p["expected_ids"] is None:
            ok = not results
            odmowy_ok += ok
        else:
            ok = bool(results) and top in p["expected_ids"]

        trafione += ok
        raport.append(
            f"  {'OK ' if ok else 'BŁĄD'}  {p['query'][:44]:46} "
            f"oczekiwano={p['expected_ids']} dostano={top}"
        )

    detale = "\n".join(raport)
    assert odmowy_ok >= 3, f"za mało poprawnych odmów: {odmowy_ok}/4\n{detale}"
    assert trafione >= 10, f"trafień {trafione}/12, wymagane 10\n{detale}"
