from agents.job_agent import JobAgent


def test_job_agent_returns_requirements():
    agent = JobAgent()
    result = agent.run(
        {
            "job_id": "job-001",
            "title": "Backend Engineer",
            "company": "FinTech Labs",
            "required_skills": ["Python", "PostgreSQL"],
            "optional_skills": ["Docker"],
        }
    )

    assert result["job_id"] == "job-001"
    assert result["required_skills"] == ["Python", "PostgreSQL"]
    assert result["optional_skills"] == ["Docker"]
