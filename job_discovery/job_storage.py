from embeddings.embedding_model import EmbeddingModel
from job_discovery.job_analyzer import JobAnalyzer
from job_discovery.job_fetcher import JobFetcher
from job_discovery.job_normalizer import JobNormalizer
from knowledge_normalization.job_schemas import NormalizedJob
from vector_store.chroma_manager import ChromaManager
from vector_store.collections import JOB_DESCRIPTIONS


class JobStorage:
    """Stores and searches normalized jobs in ChromaDB."""

    def __init__(self, embedding_model=None, chroma_manager=None):
        self.embedding_model = embedding_model or EmbeddingModel()
        self.chroma_manager = chroma_manager or ChromaManager()

    def store_job(self, job: NormalizedJob) -> str:
        job_text = (
            f"{job.title} at {job.company}. "
            f"{job.summary} "
            f"Required skills: {', '.join(job.required_skills)}."
        )
        embedding = self.embedding_model.encode_text(job_text)
        return self.chroma_manager.add_job(job=job, embedding=embedding)

    def store_jobs(self, jobs: list[NormalizedJob]) -> list[str]:
        return [self.store_job(job) for job in jobs]

    def search_jobs(
        self,
        query: str,
        n_results: int = 5,
        experience_level: str | None = None,
    ) -> list[dict]:
        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        query_embedding = self.embedding_model.encode_text(query)
        return self.chroma_manager.search_jobs(
            query_embedding=query_embedding,
            n_results=n_results,
            experience_level=experience_level,
        )

    def seed_default_jobs(self) -> int:
        """Index default job descriptions into ChromaDB if the collection is empty."""
        collection = self.chroma_manager.get_collection(JOB_DESCRIPTIONS)
        if collection.count() > 0:
            return collection.count()

        fetcher = JobFetcher()
        analyzer = JobAnalyzer(use_llm=False)
        normalizer = JobNormalizer()

        postings = fetcher.fetch_jobs(limit=20)
        normalized_jobs = [
            normalizer.normalize(posting, analyzer.analyze_job(posting))
            for posting in postings
        ]
        self.store_jobs(normalized_jobs)
        return len(normalized_jobs)
