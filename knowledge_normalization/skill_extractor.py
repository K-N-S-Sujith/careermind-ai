
import json
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from knowledge_normalization.schemas import SkillEvidence


class SkillExtractor:

    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing from .env")

        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

    def extract_skills(self, text: str) -> list[SkillEvidence]:

        if not text.strip():
            return []

        system_prompt = """
        You are a technical skill extraction system.

        Extract technical skills explicitly mentioned in the input.

        Return a JSON object with this structure:
        {
            "skills": [
                {
                    "skill_name": "Java",
                    "category": "Programming Language",
                    "evidence": "Exact supporting text from input"
                }
            ]
        }

        Rules:
        1. Never invent skills.
        2. Do not infer a skill just because it is commonly used
           with another technology.
        3. Evidence must be copied exactly from the input.
        4. Avoid duplicate skills.
        5. Return JSON only.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text}
            ],
            response_format={"type": "json_object"},
            temperature=0.1
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError("The LLM returned an empty response")

        data = json.loads(content)

        validated_skills = []

        for item in data.get("skills", []):
            skill = SkillEvidence.model_validate(item)

            # Reject evidence that is not present in the original text.
            if skill.evidence not in text:
                continue

            validated_skills.append(skill)

        return validated_skills
