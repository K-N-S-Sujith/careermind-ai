import json
from pathlib import Path

from embeddings.embedding_model import EmbeddingModel
from knowledge_normalization.schemas import (
    CandidateKnowledge,
    ProjectKnowledge,
    SkillEvidence,
)
from vector_store.chroma_manager import ChromaManager


class ResumeIndexer:
    """Indexes candidate projects and skills into ChromaDB."""

    def __init__(self, embedding_model=None, chroma_manager=None):
        self.embedding_model = embedding_model or EmbeddingModel()
        self.chroma_manager = chroma_manager or ChromaManager()

    def index_candidate_knowledge(self, candidate: CandidateKnowledge) -> dict:
        """Store all projects and skills for a candidate in ChromaDB."""
        project_ids = []
        skill_ids = []

        for project in candidate.projects:
            embedding = self.embedding_model.encode_project(project)
            project_id = self.chroma_manager.add_project(
                project=project,
                embedding=embedding,
                candidate_id=candidate.candidate_id,
            )
            project_ids.append(project_id)

        for skill in candidate.skills:
            embedding = self.embedding_model.encode_skill(skill)
            skill_id = self.chroma_manager.add_skill(
                skill=skill,
                embedding=embedding,
                candidate_id=candidate.candidate_id,
            )
            skill_ids.append(skill_id)

        return {
            "candidate_id": candidate.candidate_id,
            "projects_indexed": len(project_ids),
            "skills_indexed": len(skill_ids),
            "project_ids": project_ids,
            "skill_ids": skill_ids,
        }

    def index_from_analysis_file(
        self,
        analysis_path: str = "data/processed/resume_analysis.json",
        candidate_id: str = "sujith",
    ) -> dict:
        """Index projects and skills from a saved resume_analysis.json file."""
        path = Path(analysis_path)
        if not path.exists():
            raise FileNotFoundError(f"Analysis file not found: {analysis_path}")

        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        sections = data.get("sections", {})
        project_candidates = data.get("project_candidates", [])

        projects = []
        for index, raw_project in enumerate(project_candidates, start=1):
            lines = [line.strip() for line in raw_project.splitlines() if line.strip()]
            project_name = lines[0] if lines else f"Project {index}"
            summary = " ".join(lines[1:]) if len(lines) > 1 else raw_project

            projects.append(
                ProjectKnowledge(
                    project_name=project_name,
                    project_summary=summary,
                    domain="Software Engineering",
                    project_type="Resume Project",
                    source_text=raw_project,
                    source_evidence=[raw_project],
                )
            )

        skills = []
        skills_text = sections.get("skills", "")
        for line in skills_text.splitlines():
            clean_line = line.strip().lstrip("-•* ")
            if not clean_line:
                continue
            for part in clean_line.split(","):
                skill_name = part.strip()
                if skill_name:
                    skills.append(
                        SkillEvidence(
                            skill_name=skill_name,
                            category="Technical Skill",
                            evidence=clean_line,
                        )
                    )

        candidate = CandidateKnowledge(
            candidate_id=candidate_id,
            projects=projects,
            skills=skills,
        )
        return self.index_candidate_knowledge(candidate)
