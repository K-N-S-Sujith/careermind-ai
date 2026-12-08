import json
from unittest.mock import MagicMock, patch

import numpy as np

from knowledge_normalization.schemas import (
    CandidateKnowledge,
    ProjectKnowledge,
    SkillEvidence,
)
from rag.rag_pipeline import RAGPipeline
from vector_store.chroma_manager import ChromaManager
from vector_store.indexer import ResumeIndexer


class FakeEmbeddingModel:
    def encode_text(self, text: str):
        text_lower = text.lower()
        if "spring" in text_lower or "backend" in text_lower or "api" in text_lower:
            return np.array([1.0, 0.0, 0.0])
        return np.array([0.0, 1.0, 0.0])

    def encode_project(self, project: ProjectKnowledge):
        return self.encode_text(project.project_summary + " " + " ".join(project.technical_skills))

    def encode_skill(self, skill: SkillEvidence):
        return self.encode_text(skill.skill_name + " " + skill.evidence)


def test_end_to_end_rag_with_indexed_candidate(tmp_path, monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")

    chroma = ChromaManager(persist_directory=str(tmp_path / "chroma"))
    fake_model = FakeEmbeddingModel()
    indexer = ResumeIndexer(embedding_model=fake_model, chroma_manager=chroma)

    candidate = CandidateKnowledge(
        candidate_id="sujith",
        projects=[
            ProjectKnowledge(
                project_name="Smart Waste Collection",
                project_summary="Built backend REST APIs with Spring Boot",
                domain="Smart City",
                project_type="Full-stack",
                technical_skills=["Java", "Spring Boot"],
                capabilities=["REST API design"],
                experience_categories=["Backend"],
                source_text="Built backend REST APIs with Spring Boot",
                source_evidence=["Built backend REST APIs with Spring Boot"],
            )
        ],
        skills=[
            SkillEvidence(
                skill_name="Spring Boot",
                category="Backend Framework",
                evidence="Built backend REST APIs with Spring Boot",
            )
        ],
    )

    summary = indexer.index_candidate_knowledge(candidate)
    assert summary["projects_indexed"] == 1
    assert summary["skills_indexed"] == 1

    with patch("rag.rag_pipeline.Generator") as mock_gen_cls, patch(
        "rag.retriever.EmbeddingModel", return_value=fake_model
    ), patch("rag.retriever.ChromaManager", return_value=chroma):
        mock_gen_cls.return_value.generate.return_value = {
            "answer": "The candidate has Spring Boot backend experience.",
            "evidence": [
                {
                    "project_name": "Smart Waste Collection",
                    "support": "Built backend REST APIs with Spring Boot",
                }
            ],
            "missing_evidence": [],
            "confidence": "high",
        }

        pipeline = RAGPipeline(candidate_id="sujith")
        result = pipeline.ask("Does the candidate have backend API experience?")

    assert result["retrieved_projects"] == ["Smart Waste Collection"]
    assert "Spring Boot" in result["retrieved_skills"]
    assert result["response"]["confidence"] == "high"
    assert result["validation"]["is_grounded"] is True
