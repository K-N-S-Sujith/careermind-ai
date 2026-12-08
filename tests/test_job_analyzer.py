from job_discovery.job_analyzer import JobAnalyzer
from job_discovery.job_normalizer import JobNormalizer
from knowledge_normalization.job_schemas import JobPosting


def test_job_analyzer_and_normalizer():
    posting = JobPosting(
        job_id="job-10",
        title="Backend Engineer",
        company="CloudApps",
        location="Remote",
        raw_description=(
            "Build REST APIs using Python, FastAPI, and PostgreSQL. "
            "Nice to have: Docker and Redis."
        ),
    )

    analyzer = JobAnalyzer(use_llm=False)
    analysis = analyzer.analyze_job(posting)

    assert "Python" in analysis["required_skills"]
    assert "FastAPI" in analysis["required_skills"]
    assert "Docker" in analysis["optional_skills"]

    normalizer = JobNormalizer()
    normalized = normalizer.normalize(posting, analysis)

    assert normalized.job_id == "job-10"
    assert "Python" in normalized.required_skills
    assert "Docker" in normalized.optional_skills
