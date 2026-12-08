from agents.matching_agent import MatchingAgent


class MatchingEvaluator:
    """Evaluates MatchingAgent recommendations against labeled test cases."""

    def __init__(self, agent: MatchingAgent | None = None):
        self.agent = agent or MatchingAgent()

    def evaluate(self, dataset: list[dict]) -> dict:
        if not dataset:
            return {"total": 0, "accuracy": 0.0}

        correct = 0
        details = []

        for case in dataset:
            result = self.agent.run(
                {
                    "candidate_skills": case["candidate_skills"],
                    "required_skills": case["required_skills"],
                    "optional_skills": case.get("optional_skills", []),
                }
            )
            is_correct = result["recommendation"] == case["expected_recommendation"]
            if is_correct:
                correct += 1

            details.append(
                {
                    "expected": case["expected_recommendation"],
                    "predicted": result["recommendation"],
                    "score": result["match_score"],
                    "correct": is_correct,
                }
            )

        return {
            "total": len(dataset),
            "correct": correct,
            "accuracy": round(correct / len(dataset), 3),
            "details": details,
        }
