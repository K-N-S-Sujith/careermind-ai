
from rag.retriever import Retriever


def test_retriever_returns_results():

    retriever = Retriever(candidate_id="sujith")

    results = retriever.retrieve(
        "Experience with backend development and REST APIs"
    )

    assert isinstance(results, list)

    for result in results:
        assert "document" in result
        assert "metadata" in result
        assert "similarity" in result


def test_retriever_rejects_empty_query():

    retriever = Retriever(candidate_id="sujith")

    try:
        retriever.retrieve("")
        assert False, "Expected ValueError"
    except ValueError:
        pass
