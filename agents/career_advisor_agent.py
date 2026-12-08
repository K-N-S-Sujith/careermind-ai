from agents.base_agent import BaseAgent


class CareerAdvisorAgent(BaseAgent):
    """Recommends skills to learn and resume improvements."""

    def __init__(self, use_llm: bool = False):
        super().__init__(
            name="CareerAdvisorAgent",
            role="Recommend skills and career improvements",
            use_llm=use_llm,
        )

    def run(self, task_input: dict) -> dict:
        missing_required = task_input.get("missing_required_skills", [])
        missing_optional = task_input.get("missing_optional_skills", [])
        job_title = task_input.get("job_title", "this role")

        priority_skills = missing_required[:3] if missing_required else missing_optional[:3]

        recommendations = []
        for skill in missing_required:
            recommendations.append(
                f"Learn {skill} and build a small project demonstrating it for {job_title}."
            )

        for skill in missing_optional[:2]:
            recommendations.append(
                f"Consider adding {skill} as a bonus skill to strengthen your profile."
            )

        if not recommendations:
            recommendations.append(
                f"Your skills align well with {job_title}. Highlight measurable project outcomes on your resume."
            )

        return {
            "agent": self.name,
            "priority_skills_to_learn": priority_skills,
            "recommendations": recommendations,
        }
