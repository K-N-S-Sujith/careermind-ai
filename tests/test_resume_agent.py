from agents.resume_agent import ResumeAgent


def test_resume_agent_extracts_skills_and_projects():
    agent = ResumeAgent()
    result = agent.run(
        {
            "candidate_id": "sujith",
            "skills": [{"skill_name": "Python"}, {"skill_name": "SQL"}],
            "projects": [
                {
                    "project_name": "Smart Waste Collection",
                    "technical_skills": ["Spring Boot", "Java"],
                }
            ],
        }
    )

    assert result["candidate_id"] == "sujith"
    assert "Python" in result["skills"]
    assert "Spring Boot" in result["skills"]
    assert result["projects"] == ["Smart Waste Collection"]
