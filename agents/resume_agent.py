from agents.base_agent import BaseAgent


class ResumeAgent(BaseAgent):
    """Analyzes candidate resume skills and projects."""

    def __init__(self, use_llm: bool = False):
        super().__init__(
            name="ResumeAgent",
            role="Analyze candidate skills, projects, and experience",
            use_llm=use_llm,
        )

    def run(self, task_input: dict) -> dict:
        candidate_id = task_input.get("candidate_id", "unknown")
        skills = task_input.get("skills", [])
        projects = task_input.get("projects", [])

        normalized_skills = []
        for skill in skills:
            if isinstance(skill, dict):
                normalized_skills.append(skill.get("skill_name", ""))
            else:
                normalized_skills.append(str(skill))

        project_skills = []
        project_names = []
        for project in projects:
            if isinstance(project, dict):
                if project.get("project_name"):
                    project_names.append(project["project_name"])
                project_skills.extend(project.get("technical_skills", []))
            else:
                project_names.append(str(project))

        all_skills = list(
            dict.fromkeys([s for s in normalized_skills + project_skills if s])
        )

        return {
            "agent": self.name,
            "candidate_id": candidate_id,
            "skills": all_skills,
            "projects": project_names,
            "summary": (
                f"Candidate {candidate_id} has {len(all_skills)} identified skills "
                f"and {len(project_names)} projects."
            ),
        }
