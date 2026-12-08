from knowledge_normalization.job_schemas import JobPosting, NormalizedJob


class JobNormalizer:
    """Combines a raw JobPosting and analyzed fields into a NormalizedJob."""

    def normalize(self, posting: JobPosting, analysis: dict) -> NormalizedJob:
        required = list(dict.fromkeys(analysis.get("required_skills", [])))
        optional = [
            skill
            for skill in dict.fromkeys(analysis.get("optional_skills", []))
            if skill not in required
        ]

        return NormalizedJob(
            job_id=posting.job_id,
            title=posting.title.strip(),
            company=posting.company.strip(),
            location=posting.location.strip(),
            experience_level=analysis.get("experience_level", "Entry Level"),
            summary=analysis.get("summary", posting.raw_description[:200]),
            required_skills=required,
            optional_skills=optional,
            responsibilities=analysis.get("responsibilities", []),
            source=posting.source,
        )
