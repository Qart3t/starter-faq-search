from fastapi.testclient import TestClient

from app.main import app


def test_empty_query():
    with TestClient(app) as client:
        response = client.post(
            "/search",
            json={"query": "", "top_k": 3},
        )

    assert response.status_code == 422


def test_whitespace_query():
    with TestClient(app) as client:
        response = client.post(
            "/search",
            json={"query": "   ", "top_k": 3},
        )

    assert response.status_code == 422


def test_top_k_zero():
    with TestClient(app) as client:
        response = client.post(
            "/search",
            json={"query": "reset hasła", "top_k": 0},
        )

    assert response.status_code == 422


def test_top_k_too_large():
    with TestClient(app) as client:
        response = client.post(
            "/search",
            json={"query": "reset hasła", "top_k": 999},
        )

    assert response.status_code == 422


def test_unicode_does_not_crash():
    with TestClient(app) as client:
        response = client.post(
            "/search",
            json={"query": "你好 🚀 żółć € 日本語", "top_k": 3},
        )

    assert response.status_code == 200