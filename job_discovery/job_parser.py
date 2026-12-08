import re

from knowledge_normalization.job_schemas import JobPosting


class JobParser:
    """Cleans raw job text and extracts structured posting fields."""

    @staticmethod
    def clean_text(text: str) -> str:
        """Remove HTML tags and extra whitespace."""
        if not text:
            return ""
        no_html = re.sub(r"<[^>]+>", " ", text)
        return re.sub(r"\s+", " ", no_html).strip()

    def parse_raw_job(
        self,
        job_id: str,
        raw_text: str,
        source: str = "manual",
    ) -> JobPosting:
        """Parse plain job description text into a JobPosting."""
        if not raw_text or not raw_text.strip():
            raise ValueError("Job description cannot be empty")

        lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
        title = lines[0] if lines else "Software Engineer"
        company = "Unknown Company"
        location = "Remote"

        for line in lines[1:5]:
            lower = line.lower()
            if lower.startswith("company:"):
                company = line.split(":", 1)[1].strip() or company
            elif lower.startswith("location:"):
                location = line.split(":", 1)[1].strip() or location

        cleaned_description = self.clean_text(raw_text)

        return JobPosting(
            job_id=job_id,
            title=title,
            company=company,
            location=location,
            raw_description=cleaned_description,
            source=source,
        )
