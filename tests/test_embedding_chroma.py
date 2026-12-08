from embeddings.embedding_model import EmbeddingModel
from knowledge_normalization.schemas import ProjectKnowledge
from vector_store.chroma_manager import ChromaManager


def test_real_embedding_with_chroma(tmp_path):

    model = EmbeddingModel()

    manager = ChromaManager(
        persist_directory=str(tmp_path / "chroma_test")
    )

    project = ProjectKnowledge(
        project_name="Smart Waste Collection",
        project_summary="A waste collection system with route optimization.",
        domain="Smart City",
        project_type="Full-stack application",
        technical_skills=["Java", "Spring Boot", "React", "SQL"],
        capabilities=["Waste monitoring", "Route optimization"],
        experience_categories=["Backend Development"],
        source_text="Built a smart waste collection system using Spring Boot and React.",
        source_evidence=["Built a smart waste collection system"]
    )

    embedding = model.encode_project(project)

    manager.add_project(
        project=project,
        embedding=embedding,
        candidate_id="sujith"
    )

    query = "Experience in backend development using Java and Spring Boot"

    query_embedding = model.encode_text(query)

    results = manager.search_projects(
        query_embedding=query_embedding,
        n_results=1,
        candidate_id="sujith"
    )

    assert len(results) == 1

    print("\nRetrieved project:", results[0]["metadata"]["project_name"])
    print("Similarity:", results[0]["similarity"])