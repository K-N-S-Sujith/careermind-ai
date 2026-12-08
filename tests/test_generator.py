
import json
from unittest.mock import MagicMock

from rag.generator import Generator


def test_generator_returns_structured_answer():

    generator = Generator()

    mock_response = {
        "answer": "The candidate has backend development experience.",
        "evidence": [
            {
                "project_name": "Smart Waste Collection",
                "support": "Used Spring Boot to develop backend functionality."
            }
        ],
        "missing_evidence": [
            "Spring Security"
        ],
        "confidence": "high"
    }

    generator.client.chat.completions.create = MagicMock(
        return_value=MagicMock(
            choices=[
                MagicMock(
                    message=MagicMock(
                        content=json.dumps(mock_response)
                    )
                )
            ]
        )
    )

    result = generator.generate(
        query="Does the candidate have backend experience?",
        context="Smart Waste Collection: Built backend functionality using Spring Boot."
    )

    assert result["answer"] == mock_response["answer"]
    assert len(result["evidence"]) == 1
    assert "Spring Security" in result["missing_evidence"]


def test_generator_rejects_empty_query():

    generator = Generator()

    try:
        generator.generate("", "Some candidate context")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_generator_handles_empty_context():

    generator = Generator()

    generator.client.chat.completions.create = MagicMock(
        return_value=MagicMock(
            choices=[
                MagicMock(
                    message=MagicMock(
                        content=json.dumps({
                            "answer": "There is insufficient evidence.",
                            "evidence": [],
                            "missing_evidence": ["Backend experience"],
                            "confidence": "low"
                        })
                    )
                )
            ]
        )
    )

    result = generator.generate(
        query="Does the candidate know backend development?",
        context=""
    )

    assert result["confidence"] == "low"
