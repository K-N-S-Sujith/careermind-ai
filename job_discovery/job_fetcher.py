from job_discovery.sources import DEFAULT_JOB_SOURCES
from knowledge_normalization.job_schemas import JobPosting


class JobFetcher:
    """Fetches job postings from authorized job sources."""

    def __init__(self, sources=None):
        self.sources = sources if sources is not None else DEFAULT_JOB_SOURCES

    def fetch_jobs(
        self,
        query: str = "",
        location: str | None = None,
        limit: int = 10,
    ) -> list[JobPosting]:
        """Return matching job postings from configured sources."""
        query_lower = query.strip().lower()
        location_lower = location.strip().lower() if location else None

        results = []
        for item in self.sources:
            searchable = (
                f"{item.get('title', '')} {item.get('company', '')} "
                f"{item.get('raw_description', '')}"
            ).lower()

            if query_lower and not any(
                word in searchable for word in query_lower.split()
            ):
                continue

            item_location = item.get("location", "").lower()
            if location_lower and location_lower not in item_location:
                continue

            results.append(JobPosting.model_validate(item))
            if len(results) >= limit:
                break

        return results
