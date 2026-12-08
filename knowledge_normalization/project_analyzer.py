
import json
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL
from knowledge_normalization.schemas import ProjectKnowledge


class ProjectAnalyzer:

    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing from .env")

        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

    def analyze_project(self, project_text: str) -> ProjectKnowledge:

        if not project_text.strip():
            raise ValueError("Project description cannot be empty")

        system_prompt = """
        You are an expert resume knowledge extraction system.

        Analyze the provided project description and return valid JSON.

        Extract these fields:
        - project_name
        - project_summary
        - domain
        - project_type
        - technical_skills
        - capabilities
        - experience_categories

        Rules:
        1. Only extract information supported by the input.
        2. Never invent technologies, tools, or responsibilities.
        3. If information is unknown, use an empty string or empty list.
        4. Technical skills must be explicitly mentioned in the text.
        5. Capabilities should describe actions actually performed.
        6. Return JSON only.
        7. Do not include source_text or source_evidence.
        """

        user_prompt = f"""
        Analyze this project description:

        {project_text}
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            response_format={"type": "json_object"},
            temperature=0.1
        )

        result = response.choices[0].message.content

        if not result:
            raise ValueError("The LLM returned an empty response")

        data = json.loads(result)

        # Preserve evidence from the original resume.
        data["source_text"] = project_text
        data["source_evidence"] = [project_text]

        return ProjectKnowledge.model_validate(data)
