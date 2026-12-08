import json
from groq import Groq

from config import GROQ_API_KEY, GROQ_MODEL


class BaseAgent:
    """Base class for all CareerMind AI agents."""

    def __init__(self, name: str, role: str, use_llm: bool = False):
        self.name = name
        self.role = role
        self.use_llm = use_llm and bool(GROQ_API_KEY)
        self.client = Groq(api_key=GROQ_API_KEY) if self.use_llm else None
        self.model = GROQ_MODEL

    def call_llm_json(self, system_prompt: str, user_prompt: str) -> dict:
        """Helper for subclasses that want structured JSON from Groq."""
        if not self.client:
            raise ValueError("GROQ_API_KEY is missing or LLM mode is disabled")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            response_format={"type": "json_object"},
            temperature=0.1,
        )
        return json.loads(response.choices[0].message.content)

    def run(self, task_input: dict) -> dict:
        raise NotImplementedError("Subclasses must implement run()")
