from mcp.tools import (
    compare_candidate_and_job,
    get_job_details,
    search_job_sources,
)


def test_search_and_get_job_details():
    jobs = search_job_sources(query="AI")
    assert len(jobs) >= 1

    details = get_job_details("job-001")
    assert details["job_id"] == "job-001"
    assert "Python" in details["required_skills"]


def test_compare_candidate_and_job():
    comparison = compare_candidate_and_job(
        candidate_skills=[
            "Python",
            "Java",
            "Spring Boot",
            "FastAPI",
            "PostgreSQL",
            "Docker",
            "Git",
            "REST APIs",
        ],
        job_id="job-001",
    )

    assert comparison["job_id"] == "job-001"
    assert comparison["match_result"]["match_score"] > 50
