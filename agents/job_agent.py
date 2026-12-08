from agents.base_agent import BaseAgent


class JobAgent(BaseAgent):
    """Analyzes job requirements and extracts key skills."""

    def __init__(self, use_llm: bool = False):
        super().__init__(
            name="JobAgent",
            role="Analyze job requirements and skills",
            use_llm=use_llm,
        )

    def run(self, task_input: dict) -> dict:
        return {
            "agent": self.name,
            "job_id": task_input.get("job_id", "unknown"),
            "title": task_input.get("title", "Software Engineer"),
            "company": task_input.get("company", "Unknown"),
            "experience_level": task_input.get("experience_level", "Entry Level"),
            "required_skills": list(task_input.get("required_skills", [])),
            "optional_skills": list(task_input.get("optional_skills", [])),
        }
