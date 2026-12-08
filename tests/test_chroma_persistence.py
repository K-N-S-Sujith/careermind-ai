
from vector_store.chroma_manager import ChromaManager


def test_chroma_persistence(tmp_path):

    db_path = str(tmp_path / "persistent_db")

    # First database instance: store data
    manager1 = ChromaManager(persist_directory=db_path)

    collection1 = manager1.get_collection("candidate_projects")

    collection1.upsert(
        ids=["project-1"],
        embeddings=[[1.0, 0.0, 0.0]],
        documents=["Spring Boot backend project"],
        metadatas=[{
            "candidate_id": "sujith",
            "project_name": "Backend Project"
        }]
    )

    # Second database instance: reopen the same database
    manager2 = ChromaManager(persist_directory=db_path)

    collection2 = manager2.get_collection("candidate_projects")

    results = collection2.query(
        query_embeddings=[[1.0, 0.0, 0.0]],
        n_results=1
    )

    assert results["ids"][0][0] == "project-1"

    print("Retrieved after reopening:", results["ids"][0][0])
