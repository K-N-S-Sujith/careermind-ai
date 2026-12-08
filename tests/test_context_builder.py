
from rag.context_builder import ContextBuilder


def test_context_builder():

    builder = ContextBuilder()

    retrieved_results = [
        {
            "document": "Developed REST APIs using Spring Boot.",
            "metadata": {
                "project_name": "Smart Waste Collection",
                "domain": "Smart City",
                "project_type": "Full-stack application",
                "source_text": "Built a waste collection system using Spring Boot."
            },
            "similarity": 0.75
        }
    ]

    context = builder.build_context(retrieved_results)

    assert "Smart Waste Collection" in context
    assert "Spring Boot" in context
    assert "Original Resume Evidence" in context


def test_empty_retrieval():

    builder = ContextBuilder()

    context = builder.build_context([])

    assert "No relevant candidate experience" in context


def test_context_size_limit():

    builder = ContextBuilder(max_context_chars=100)

    retrieved_results = [
        {
            "document": "A" * 500,
            "metadata": {
                "project_name": "Test Project",
                "domain": "Testing",
                "project_type": "Software",
                "source_text": "Test evidence"
            }
        }
    ]

    context = builder.build_context(retrieved_results)

    assert len(context) <= 100
