from fastapi.testclient import TestClient

from api.routes import app


client = TestClient(app)


def test_missing_user_header_returns_401():
    response = client.get("/profile/sujith")
    assert response.status_code == 401


def test_unknown_job_returns_404():
    response = client.post(
        "/match",
        json={
            "candidate_id": "sujith",
            "skills": ["Python"],
            "projects": [],
            "job_id": "non-existent-job",
        },
    )
    assert response.status_code == 404


def test_empty_ask_query_returns_400():
    response = client.post(
        "/ask",
        json={"candidate_id": "sujith", "query": "   "},
    )
    assert response.status_code == 400
