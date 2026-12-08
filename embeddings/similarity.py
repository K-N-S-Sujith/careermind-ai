
import numpy as np


def cosine_similarity(vector_a, vector_b):

    vector_a = np.asarray(vector_a, dtype=np.float32).flatten()
    vector_b = np.asarray(vector_b, dtype=np.float32).flatten()

    if vector_a.shape != vector_b.shape:
        raise ValueError("Vectors must have the same dimensions")

    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)

    if norm_a == 0 or norm_b == 0:
        raise ValueError("Cannot compare zero vectors")

    similarity = np.dot(vector_a, vector_b) / (norm_a * norm_b)

    return float(similarity)


def rank_by_similarity(query_vector, candidate_vectors):

    query_vector = np.asarray(query_vector, dtype=np.float32).flatten()
    candidate_vectors = np.asarray(candidate_vectors, dtype=np.float32)

    if candidate_vectors.ndim != 2:
        raise ValueError("Candidate vectors must be a 2D array")

    if query_vector.shape[0] != candidate_vectors.shape[1]:
        raise ValueError("Vector dimensions do not match")

    query_norm = np.linalg.norm(query_vector)
    candidate_norms = np.linalg.norm(candidate_vectors, axis=1)

    if query_norm == 0 or np.any(candidate_norms == 0):
        raise ValueError("Cannot compare zero vectors")

    similarities = (
        candidate_vectors @ query_vector
    ) / (candidate_norms * query_norm)

    ranked_results = sorted(
        enumerate(similarities.tolist()),
        key=lambda item: item[1],
        reverse=True
    )

    return ranked_results
