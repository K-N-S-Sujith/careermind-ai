from unittest.mock import patch

from fastapi.testclient import TestClient

from api.routes import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "CareerMind AI" in response.text


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_jobs_endpoint():
    response = client.get("/jobs", params={"query": "Backend"})
    assert response.status_code == 200
    data = response.json()
    assert len(data["jobs"]) >= 1


def test_match_endpoint():
    response = client.post(
        "/match",
        json={
            "candidate_id": "sujith",
            "skills": ["Python", "FastAPI", "PostgreSQL", "Git"],
            "projects": [],
            "job_id": "job-001",
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert "match_result" in data
    assert "career_advice" in data


def test_upload_resume_endpoint_rejects_unsupported_type():
    response = client.post(
        "/upload-resume",
        data={"candidate_id": "sujith"},
        files={"file": ("resume.txt", b"hello", "text/plain")},
    )
    assert response.status_code == 400


def test_upload_resume_endpoint_success(tmp_path):
    with patch("api.routes.UPLOAD_DIR", tmp_path), patch(
        "api.routes.PROCESSED_DIR", tmp_path
    ), patch(
        "api.routes.process_resume",
        return_value={
            "document": "resume.pdf",
            "file_type": "pdf",
            "sections": {"skills": "Python, FastAPI"},
            "project_candidates": ["CareerMind AI Built with Python"],
        },
    ), patch("api.routes.ResumeIndexer") as mock_indexer:
        mock_indexer.return_value.index_from_analysis_file.return_value = {
            "projects_indexed": 1,
            "skills_indexed": 2,
        }

        response = client.post(
            "/upload-resume",
            data={"candidate_id": "sujith"},
            files={"file": ("resume.pdf", b"%PDF-1.4 fake", "application/pdf")},
        )

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "uploaded_and_indexed"
    assert data["projects_indexed"] == 1
    assert data["skills_indexed"] == 2
