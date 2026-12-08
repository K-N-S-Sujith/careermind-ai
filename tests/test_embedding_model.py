
import numpy as np

from knowledge_normalization.schemas import ProjectKnowledge
from vector_store.chroma_manager import ChromaManager


def test_add_and_search_normalized_project(tmp_path):

    manager = ChromaManager(
        persist_directory=str(tmp_path / "chroma_test")
    )

    project = ProjectKnowledge(
        project_name="Todo SaaS Platform",
        project_summary="A full-stack Todo application with authentication and payment integration.",
        domain="Task Management",
        project_type="Full-stack SaaS application",
        technical_skills=[
            "React.js", "Node.js", "MongoDB", "Redis"
        ],
        capabilities=[
            "REST API development",
            "JWT authentication",
            "Payment integration"
        ],
        experience_categories=[
            "Full-stack development",
            "Backend development"
        ],
        source_text="Developed a full-stack SaaS Todo application using React.js, Node.js, MongoDB and Redis.",
        source_evidence=[
            "Developed a full-stack SaaS Todo application"
        ]
    )

    # Simulated embedding for an isolated database test.
    embedding = np.array([1.0, 0.0, 0.0])

    manager.add_project(
        project=project,
        embedding=embedding,
        candidate_id="candidate-1"
    )

    results = manager.search_projects(
        query_embedding=embedding,
        n_results=1,
        candidate_id="candidate-1"
    )

    assert len(results) == 1
    assert results[0]["metadata"]["project_name"] == "Todo SaaS Platform"
    assert results[0]["similarity"] == 1.0
