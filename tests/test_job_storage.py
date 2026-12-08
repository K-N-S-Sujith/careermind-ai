import numpy as np

from job_discovery.job_storage import JobStorage
from knowledge_normalization.job_schemas import NormalizedJob
from vector_store.chroma_manager import ChromaManager


class FakeJobEmbeddingModel:
    def encode_text(self, text: str):
        if "python" in text.lower() or "fastapi" in text.lower():
            return np.array([1.0, 0.0, 0.0])
        return np.array([0.0, 1.0, 0.0])


def test_store_and_search_jobs(tmp_path):
    chroma = ChromaManager(persist_directory=str(tmp_path / "chroma_jobs"))
    storage = JobStorage(
        embedding_model=FakeJobEmbeddingModel(),
        chroma_manager=chroma,
    )

    job = NormalizedJob(
        job_id="job-1",
        title="Python Backend Developer",
        company="FinTech Labs",
        location="Remote",
        experience_level="Entry Level",
        summary="Build APIs with Python and FastAPI.",
        required_skills=["Python", "FastAPI"],
        optional_skills=["Docker"],
    )

    storage.store_job(job)
    results = storage.search_jobs("Python FastAPI developer", n_results=1)

    assert len(results) == 1
    assert results[0]["metadata"]["title"] == "Python Backend Developer"
