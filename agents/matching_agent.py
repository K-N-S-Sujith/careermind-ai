from agents.base_agent import BaseAgent


class MatchingAgent(BaseAgent):
    """Evaluates candidate-job compatibility using skill overlap."""

    def __init__(self, use_llm: bool = False):
        super().__init__(
            name="MatchingAgent",
            role="Evaluate candidate-job compatibility",
            use_llm=use_llm,
        )

    def run(self, task_input: dict) -> dict:
        candidate_skills = task_input.get("candidate_skills", [])
        required_skills = task_input.get("required_skills", [])
        optional_skills = task_input.get("optional_skills", [])

        candidate_lower = {skill.strip().lower() for skill in candidate_skills}

        matched_required = [
            skill for skill in required_skills if skill.strip().lower() in candidate_lower
        ]
        missing_required = [
            skill for skill in required_skills if skill.strip().lower() not in candidate_lower
        ]
        matched_optional = [
            skill for skill in optional_skills if skill.strip().lower() in candidate_lower
        ]
        missing_optional = [
            skill for skill in optional_skills if skill.strip().lower() not in candidate_lower
        ]

        if required_skills:
            required_ratio = len(matched_required) / len(required_skills)
        else:
            required_ratio = 1.0

        optional_bonus = 0.0
        if optional_skills:
            optional_bonus = (len(matched_optional) / len(optional_skills)) * 15.0

        raw_score = (required_ratio * 85.0) + optional_bonus
        match_score = round(min(100.0, raw_score), 1)

        if match_score >= 75:
            recommendation = "Strong Match"
        elif match_score >= 45:
            recommendation = "Moderate Match"
        else:
            recommendation = "Low Match"

        return {
            "agent": self.name,
            "match_score": match_score,
            "recommendation": recommendation,
            "matched_skills": matched_required + matched_optional,
            "missing_required_skills": missing_required,
            "missing_optional_skills": missing_optional,
        }
