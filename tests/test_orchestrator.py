from agents.orchestrator import AgentOrchestrator


def test_orchestrator_end_to_end():
    orchestrator = AgentOrchestrator()

    candidate_data = {
        "candidate_id": "sujith",
        "skills": ["Python", "FastAPI", "PostgreSQL", "Git"],
        "projects": [
            {
                "project_name": "CareerMind AI",
                "technical_skills": ["Python", "ChromaDB"],
            }
        ],
    }

    job_data = {
        "job_id": "job-001",
        "title": "Junior Backend Engineer",
        "company": "FinTech Labs",
        "required_skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
        "optional_skills": ["Redis"],
    }

    result = orchestrator.evaluate_candidate_for_job(candidate_data, job_data)

    assert "candidate_analysis" in result
    assert "job_analysis" in result
    assert result["match_result"]["missing_required_skills"] == ["Docker"]
    assert "Docker" in result["career_advice"]["priority_skills_to_learn"]
