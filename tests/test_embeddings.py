
import pytest

from embeddings.similarity import (
    cosine_similarity,
    rank_by_similarity
)


def test_identical_vectors():
    vector_a = [1, 2, 3]

    result = cosine_similarity(vector_a, vector_a)

    assert result == pytest.approx(1.0)


def test_orthogonal_vectors():
    vector_a = [1, 0]
    vector_b = [0, 1]

    result = cosine_similarity(vector_a, vector_b)

    assert result == pytest.approx(0.0)


def test_different_dimensions():
    with pytest.raises(ValueError):
        cosine_similarity([1, 2], [1, 2, 3])


def test_ranking():
    query = [1, 0]

    candidates = [
        [0, 1],
        [0.9, 0.1],
        [1, 0]
    ]

    results = rank_by_similarity(query, candidates)

    assert results[0][0] == 2
    assert results[1][0] == 1
    assert results[2][0] == 0
