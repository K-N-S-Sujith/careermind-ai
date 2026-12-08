
import numpy as np

from vector_store.chroma_manager import ChromaManager


def test_store_and_search_project(tmp_path):

    manager = ChromaManager(
        persist_directory=str(tmp_path / "chroma_test")
    )

    collection = manager.get_collection("candidate_projects")

    collection.upsert(
        ids=["project-1"],
        embeddings=[[1.0, 0.0, 0.0]],
        documents=["Developed REST APIs using Spring Boot"],
        metadatas=[{
            "candidate_id": "candidate-1",
            "project_name": "Backend Project"
        }]
    )

    results = collection.query(
        query_embeddings=[[0.9, 0.1, 0.0]],
        n_results=1,
        include=["documents", "metadatas", "distances"]
    )

    assert results["ids"][0][0] == "project-1"
    assert results["metadatas"][0][0]["project_name"] == "Backend Project"


def test_unknown_collection(tmp_path):

    manager = ChromaManager(
        persist_directory=str(tmp_path / "chroma_test")
    )

    try:
        manager.get_collection("unknown_collection")
        assert False, "Expected ValueError"
    except ValueError:
        pass
