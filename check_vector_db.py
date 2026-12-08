from embeddings.embedding_model import EmbeddingModel
from vector_store.chroma_manager import ChromaManager
from vector_store.collections import (
    CANDIDATE_PROJECTS,
    CANDIDATE_SKILLS,
    JOB_DESCRIPTIONS,
)


def main():
    manager = ChromaManager()

    print("\n===== ChromaDB Status =====")
    for name in [CANDIDATE_PROJECTS, CANDIDATE_SKILLS, JOB_DESCRIPTIONS]:
        collection = manager.get_collection(name)
        print(f"- {name}: {collection.count()} records")

    projects_collection = manager.get_collection(CANDIDATE_PROJECTS)
    if projects_collection.count() > 0:
        model = EmbeddingModel()
        query_embedding = model.encode_text("backend development and APIs")
        results = manager.search_projects(query_embedding, n_results=3)

        print("\nSample Project Search Results:")
        for result in results:
            name = result["metadata"].get("project_name", "Unknown")
            score = round(result["similarity"], 3)
            print(f"- {name} (similarity: {score})")


if __name__ == "__main__":
    main()
