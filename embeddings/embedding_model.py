
from sentence_transformers import SentenceTransformer
from knowledge_normalization.schemas import ProjectKnowledge, SkillEvidence


class EmbeddingModel:

    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def encode_text(self, text: str):
        if not text.strip():
            raise ValueError("Text cannot be empty")

        return self.model.encode(
            text,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

    def encode_texts(self, texts: list[str]):
        if not texts:
            raise ValueError("Text list cannot be empty")

        if any(not text.strip() for text in texts):
            raise ValueError("Text list contains an empty value")

        return self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

    def encode_project(self, project: ProjectKnowledge):
        project_text = f"""
        Project Name: {project.project_name}
        Summary: {project.project_summary}
        Domain: {project.domain}
        Project Type: {project.project_type}
        Technical Skills: {", ".join(project.technical_skills)}
        Capabilities: {", ".join(project.capabilities)}
        Experience Categories: {", ".join(project.experience_categories)}
        """

        return self.encode_text(project_text)

    def encode_skill(self, skill: SkillEvidence):
        skill_text = f"""
        Skill: {skill.skill_name}
        Category: {skill.category}
        Evidence: {skill.evidence}
        """

        return self.encode_text(skill_text)
