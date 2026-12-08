from embeddings.embedding_model import EmbeddingModel
from vector_store.chroma_manager import ChromaManager


def search_candidate_projects(candidate_id: str, query: str, n_results: int = 3) -> list[dict]:
    """Tool for agents to search candidate projects in ChromaDB."""
    model = EmbeddingModel()
    chroma = ChromaManager()
    query_embedding = model.encode_text(query)
    return chroma.search_projects(
        query_embedding=query_embedding,
        n_results=n_results,
        candidate_id=candidate_id,
    )


def search_candidate_skills(candidate_id: str, query: str, n_results: int = 5) -> list[dict]:
    """Tool for agents to search candidate skills in ChromaDB."""
    model = EmbeddingModel()
    chroma = ChromaManager()
    query_embedding = model.encode_text(query)
    return chroma.search_skills(
        query_embedding=query_embedding,
        n_results=n_results,
        candidate_id=candidate_id,
    )


def search_jobs(query: str, n_results: int = 5) -> list[dict]:
    """Tool for agents to search stored jobs in ChromaDB."""
    model = EmbeddingModel()
    chroma = ChromaManager()
    query_embedding = model.encode_text(query)
    return chroma.search_jobs(
        query_embedding=query_embedding,
        n_results=n_results,
    )
