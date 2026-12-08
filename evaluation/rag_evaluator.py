class RAGEvaluator:
    """Evaluates RAG pipeline responses for groundedness and keyword coverage."""

    def evaluate(self, pipeline, dataset: list[dict]) -> dict:
        if not dataset:
            return {"total": 0, "grounded_rate": 0.0, "keyword_coverage": 0.0}

        grounded_count = 0
        coverages = []

        for case in dataset:
            result = pipeline.ask(case["query"])
            validation = result.get("validation", {})
            if validation.get("is_grounded", False):
                grounded_count += 1

            answer_lower = result.get("response", {}).get("answer", "").lower()
            expected_keywords = case.get("expected_keywords", [])
            if expected_keywords:
                matched = sum(1 for kw in expected_keywords if kw.lower() in answer_lower)
                coverages.append(matched / len(expected_keywords))
            else:
                coverages.append(1.0)

        return {
            "total": len(dataset),
            "grounded_rate": round(grounded_count / len(dataset), 3),
            "keyword_coverage": round(sum(coverages) / len(coverages), 3),
        }
