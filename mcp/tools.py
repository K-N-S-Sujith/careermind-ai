from agents.matching_agent import MatchingAgent
from job_discovery.job_analyzer import JobAnalyzer
from job_discovery.job_fetcher import JobFetcher
from job_discovery.job_normalizer import JobNormalizer
from job_discovery.sources import DEFAULT_JOB_SOURCES


def search_job_sources(query: str = "", location: str | None = None, limit: int = 5) -> list[dict]:
    """Search authorized job sources and return matching job postings."""
    fetcher = JobFetcher()
    postings = fetcher.fetch_jobs(query=query, location=location, limit=limit)
    return [posting.model_dump() for posting in postings]


def get_job_details(job_id: str) -> dict:
    """Retrieve normalized details for a specific job ID."""
    for item in DEFAULT_JOB_SOURCES:
        if item["job_id"] == job_id:
            fetcher = JobFetcher(sources=[item])
            posting = fetcher.fetch_jobs(limit=1)[0]
            analyzer = JobAnalyzer(use_llm=False)
            normalizer = JobNormalizer()
            analysis = analyzer.analyze_job(posting)
            return normalizer.normalize(posting, analysis).model_dump()

    raise ValueError(f"Job not found: {job_id}")


def search_candidate_skills_tool(
    candidate_id: str,
    query: str,
    n_results: int = 5,
    retriever=None,
) -> list[dict]:
    """Search candidate skills stored in ChromaDB."""
    if retriever is None:
        from rag.retriever import Retriever

        retriever = Retriever(candidate_id=candidate_id, n_skills=n_results)

    return retriever.retrieve_skills(query)


def get_candidate_project_evidence_tool(
    candidate_id: str,
    query: str,
    n_results: int = 3,
    retriever=None,
) -> list[dict]:
    """Retrieve candidate project evidence from ChromaDB."""
    if retriever is None:
        from rag.retriever import Retriever

        retriever = Retriever(candidate_id=candidate_id, n_results=n_results)

    return retriever.retrieve(query)


def compare_candidate_and_job(candidate_skills: list[str], job_id: str) -> dict:
    """Compare candidate skills against a job's required and optional skills."""
    job = get_job_details(job_id)
    matcher = MatchingAgent()
    match_result = matcher.run(
        {
            "candidate_skills": candidate_skills,
            "required_skills": job["required_skills"],
            "optional_skills": job["optional_skills"],
        }
    )
    return {
        "job_id": job_id,
        "job_title": job["title"],
        "company": job["company"],
        "match_result": match_result,
    }


MCP_TOOL_REGISTRY = {
    "search_job_sources": {
        "description": "Search authorized job sources by keyword and location.",
        "handler": search_job_sources,
    },
    "get_job_details": {
        "description": "Get structured details for a job by job_id.",
        "handler": get_job_details,
    },
    "search_candidate_skills": {
        "description": "Search candidate skills in the vector database.",
        "handler": search_candidate_skills_tool,
    },
    "get_candidate_project_evidence": {
        "description": "Retrieve candidate project evidence for a query.",
        "handler": get_candidate_project_evidence_tool,
    },
    "compare_candidate_and_job": {
        "description": "Compare candidate skills with job requirements.",
        "handler": compare_candidate_and_job,
    },
}
