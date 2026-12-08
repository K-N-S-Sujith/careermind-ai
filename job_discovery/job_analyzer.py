import json
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from knowledge_normalization.job_schemas import JobPosting


COMMON_SKILLS = [
    "Python",
    "Java",
    "Spring Boot",
    "FastAPI",
    "React",
    "SQL",
    "PostgreSQL",
    "Docker",
    "Git",
    "REST APIs",
    "ChromaDB",
    "Sentence Transformers",
    "Redis",
    "AWS",
]


class JobAnalyzer:
    """Extracts required/optional skills and summary from a JobPosting."""

    def __init__(self, use_llm=True):
        self.use_llm = use_llm and bool(GROQ_API_KEY)
        self.client = Groq(api_key=GROQ_API_KEY) if self.use_llm else None
        self.model = GROQ_MODEL

    def analyze_job(self, posting: JobPosting) -> dict:
        """Analyze a job posting using Groq LLM or rule-based fallback."""
        if not posting.raw_description.strip():
            raise ValueError("Job description cannot be empty")

        if self.use_llm and self.client:
            return self._analyze_with_llm(posting)

        return self._analyze_with_rules(posting)

    def _analyze_with_llm(self, posting: JobPosting) -> dict:
        system_prompt = """
        You are a job description analyzer.
        Return valid JSON with:
        {
            "summary": "Brief 1-2 sentence summary",
            "experience_level": "Entry Level, Mid Level, or Senior",
            "required_skills": ["Skill1", "Skill2"],
            "optional_skills": ["Skill3"],
            "responsibilities": ["Responsibility 1"]
        }
        Only extract skills explicitly mentioned in the job description.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": posting.raw_description},
            ],
            response_format={"type": "json_object"},
            temperature=0.1,
        )

        content = response.choices[0].message.content
        return json.loads(content)

    def _analyze_with_rules(self, posting: JobPosting) -> dict:
        text_lower = posting.raw_description.lower()

        optional_markers = ["nice to have", "optional", "preferred"]
        split_index = len(text_lower)
        for marker in optional_markers:
            idx = text_lower.find(marker)
            if idx != -1 and idx < split_index:
                split_index = idx

        required_text = text_lower[:split_index]
        optional_text = text_lower[split_index:]

        required_skills = [
            skill for skill in COMMON_SKILLS if skill.lower() in required_text
        ]
        optional_skills = [
            skill
            for skill in COMMON_SKILLS
            if skill.lower() in optional_text and skill not in required_skills
        ]

        experience_level = "Entry Level"
        if "senior" in text_lower:
            experience_level = "Senior"
        elif "mid" in text_lower or "3+ years" in text_lower:
            experience_level = "Mid Level"

        summary = posting.raw_description[:200].strip()
        if len(posting.raw_description) > 200:
            summary += "..."

        return {
            "summary": summary,
            "experience_level": experience_level,
            "required_skills": required_skills,
            "optional_skills": optional_skills,
            "responsibilities": [posting.title],
        }
