import json
from pathlib import Path

from job_discovery.sources import DEFAULT_JOB_SOURCES


def read_jobs_resource() -> dict:
    """Return available job listings as a resource payload."""
    return {
        "uri": "career://jobs",
        "mimeType": "application/json",
        "data": DEFAULT_JOB_SOURCES,
    }


def read_resume_analysis_resource(
    analysis_path: str = "data/processed/resume_analysis.json",
) -> dict:
    """Return the latest processed resume analysis if available."""
    path = Path(analysis_path)
    if not path.exists():
        data = {"message": "No processed resume analysis found."}
    else:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

    return {
        "uri": "career://candidate/resume_analysis",
        "mimeType": "application/json",
        "data": data,
    }


MCP_RESOURCE_REGISTRY = {
    "career://jobs": {
        "name": "Available Job Sources",
        "description": "List of job postings from authorized sources.",
        "handler": read_jobs_resource,
    },
    "career://candidate/resume_analysis": {
        "name": "Processed Resume Analysis",
        "description": "Latest extracted sections and project candidates.",
        "handler": read_resume_analysis_resource,
    },
}
