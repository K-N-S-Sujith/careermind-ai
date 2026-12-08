
import json

from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


class Generator:

    def __init__(self):

        if not GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is missing")

        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_MODEL

    def generate(self, query, context):

        if not query or not query.strip():
            raise ValueError("Query cannot be empty")

        if not context or not context.strip():
            context = "No relevant candidate evidence was retrieved."

        system_prompt = """
        You are CareerMind AI, an evidence-based career assistant.

        Your responsibility is to analyze candidate information
        and answer questions using only the supplied context.

        STRICT RULES:

        1. Never invent candidate skills, qualifications,
           projects, or work experience.

        2. Use only the supplied candidate context.

        3. If evidence is insufficient, explicitly say so.

        4. Distinguish between demonstrated skills and
           skills that are not established by the evidence.

        5. Do not treat semantic similarity as proof of expertise.

        6. Mention relevant project names when supporting
           your conclusions.

        7. Be clear, professional, and concise.

        Return your answer as valid JSON with these fields:

        {
            "answer": "Your detailed answer",
            "evidence": [
                {
                    "project_name": "Project name",
                    "support": "Supporting evidence"
                }
            ],
            "missing_evidence": [
                "Skills or experience not established by the context"
            ],
            "confidence": "high, medium, or low"
        }
        """

        user_prompt = f"""
        CANDIDATE CONTEXT:

        {context}

        USER QUESTION:

        {query}

        Analyze the candidate and return the required JSON.
        """

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )

        result = response.choices[0].message.content

        return json.loads(result)
