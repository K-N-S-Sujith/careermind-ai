from embeddings.embedding_model import EmbeddingModel
from vector_store.chroma_manager import ChromaManager


class Retriever:

    def __init__(self, candidate_id, n_results=3, n_skills=5):

        self.candidate_id = candidate_id
        self.n_results = n_results
        self.n_skills = n_skills

        self.embedding_model = EmbeddingModel()
        self.chroma_manager = ChromaManager()

    def retrieve(self, query):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        query_embedding = self.embedding_model.encode_text(query)

        return self.chroma_manager.search_projects(
            query_embedding=query_embedding,
            n_results=self.n_results,
            candidate_id=self.candidate_id
        )

    def retrieve_skills(self, query):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        query_embedding = self.embedding_model.encode_text(query)

        return self.chroma_manager.search_skills(
            query_embedding=query_embedding,
            n_results=self.n_skills,
            candidate_id=self.candidate_id
        )

    def retrieve_jobs(self, query, n_results=3):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        query_embedding = self.embedding_model.encode_text(query)

        return self.chroma_manager.search_jobs(
            query_embedding=query_embedding,
            n_results=n_results,
        )

    def retrieve_all(self, query):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        query_embedding = self.embedding_model.encode_text(query)

        projects = self.chroma_manager.search_projects(
            query_embedding=query_embedding,
            n_results=self.n_results,
            candidate_id=self.candidate_id
        )

        skills = self.chroma_manager.search_skills(
            query_embedding=query_embedding,
            n_results=self.n_skills,
            candidate_id=self.candidate_id
        )

        return {
            "projects": projects,
            "skills": skills,
        }
