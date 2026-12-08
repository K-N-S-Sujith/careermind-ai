
from unittest.mock import MagicMock, patch

from rag.rag_pipeline import RAGPipeline


@patch("rag.rag_pipeline.Generator")
@patch("rag.rag_pipeline.ContextBuilder")
@patch("rag.rag_pipeline.Retriever")
def test_rag_pipeline(
    mock_retriever,
    mock_context_builder,
    mock_generator
):

    mock_retriever.return_value.retrieve.return_value = [
        {
            "document": "Spring Boot backend project",
            "metadata": {
                "project_name": "Smart Waste Collection"
            },
            "similarity": 0.8
        }
    ]

    mock_context_builder.return_value.build_context.return_value = (
        "Candidate developed a backend using Spring Boot."
    )

    mock_generator.return_value.generate.return_value = {
        "answer": "The candidate has backend experience.",
        "evidence": [],
        "missing_evidence": [],
        "confidence": "high"
    }

    pipeline = RAGPipeline(candidate_id="sujith")

    result = pipeline.ask(
        "Does the candidate have backend experience?"
    )

    assert result["retrieved_projects"] == [
        "Smart Waste Collection"
    ]

    assert result["response"]["confidence"] == "high"
