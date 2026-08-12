"""Cienka warstwa HTTP nad FaqSearch. Zostawiona celowo prawie pusta."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from app.search import FaqSearch

FAQ_PATH = Path(__file__).resolve().parent.parent / "data" / "faq.json"

app = FastAPI(title="FAQ Search")


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


def load_faq() -> list[dict]:
    return json.loads(FAQ_PATH.read_text(encoding="utf-8"))


engine: FaqSearch | None = None


@app.on_event("startup")
def startup() -> None:
    global engine
    # TODO: czy przygotowanie embeddingów powinno dziać się tutaj? Uzasadnij w README.
    engine = FaqSearch(load_faq())

"""Cienka warstwa HTTP nad FaqSearch. Zostawiona celowo prawie pusta."""

from __future__ import annotations

import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

from app.search import FaqSearch

FAQ_PATH = Path(__file__).resolve().parent.parent / "data" / "faq.json"

app = FastAPI(title="FAQ Search")


class SearchRequest(BaseModel):
    query: str
    top_k: int = 3


def load_faq() -> list[dict]:
    return json.loads(FAQ_PATH.read_text(encoding="utf-8"))


engine: FaqSearch | None = None


@app.on_event("startup")
def startup() -> None:
    global engine
    # TODO: czy przygotowanie embeddingów powinno dziać się tutaj? Uzasadnij w README.
    engine = FaqSearch(load_faq())


@app.post("/search")
def search(req: SearchRequest) -> dict:
    if engine is None:
        return {
            "results": [],
            "found": False,
        }

    results = engine.search(
        req.query,
        top_k=req.top_k,
    )

    return {
        "results": results,
        "found": bool(results),
    }








