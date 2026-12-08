class RetrievalEvaluator:
    """Evaluates retrieval accuracy using Hit Rate and Recall@K."""

    def evaluate(self, retriever, dataset: list[dict]) -> dict:
        if not dataset:
            return {"total": 0, "hit_rate": 0.0, "avg_recall": 0.0}

        hits = 0
        recalls = []

        for case in dataset:
            query = case["query"]
            expected = set(case["expected_projects"])
            results = retriever.retrieve(query)

            retrieved_names = {
                item.get("metadata", {}).get("project_name", "")
                for item in results
            }

            matched = expected.intersection(retrieved_names)
            if matched:
                hits += 1

            recall = len(matched) / len(expected) if expected else 1.0
            recalls.append(recall)

        return {
            "total": len(dataset),
            "hits": hits,
            "hit_rate": round(hits / len(dataset), 3),
            "avg_recall": round(sum(recalls) / len(recalls), 3),
        }
