from agents.matching_agent import MatchingAgent


def test_matching_agent_scores_candidate():
    agent = MatchingAgent()
    result = agent.run(
        {
            "candidate_skills": ["Python", "FastAPI", "PostgreSQL"],
            "required_skills": ["Python", "FastAPI", "Docker"],
            "optional_skills": ["Redis"],
        }
    )

    assert result["match_score"] > 50
    assert "Python" in result["matched_skills"]
    assert result["missing_required_skills"] == ["Docker"]
    assert result["recommendation"] == "Moderate Match"
