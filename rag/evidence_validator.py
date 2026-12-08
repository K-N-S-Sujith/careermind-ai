from rag.response_schema import RAGResponse


class EvidenceValidator:
    """Validates generated RAG answers against retrieved records and calibrates confidence."""

    VALID_CONFIDENCE = {"high", "medium", "low"}

    def validate(
        self,
        response: dict,
        retrieved_projects: list[dict],
        retrieved_skills: list[dict] | None = None,
    ) -> dict:
        """Verify evidence items and calibrate confidence based on retrieval support."""
        retrieved_skills = retrieved_skills or []
        parsed = RAGResponse.model_validate(response)

        known_projects = {
            item.get("metadata", {}).get("project_name", "").strip().lower()
            for item in retrieved_projects
            if item.get("metadata", {}).get("project_name")
        }
        known_skills = {
            item.get("metadata", {}).get("skill_name", "").strip().lower()
            for item in retrieved_skills
            if item.get("metadata", {}).get("skill_name")
        }

        combined_source_text = " ".join(
            [
                item.get("document", "") + " " + item.get("metadata", {}).get("source_text", "")
                for item in retrieved_projects + retrieved_skills
            ]
        ).lower()

        verified_evidence = []
        rejected_evidence = []

        for item in parsed.evidence:
            name_lower = item.project_name.strip().lower()
            support_lower = item.support.strip().lower()

            name_matches = (
                name_lower in known_projects
                or name_lower in known_skills
                or (name_lower and name_lower in combined_source_text)
            )
            support_words = [word for word in support_lower.split() if len(word) > 3]
            overlap = sum(1 for word in support_words if word in combined_source_text)
            support_grounded = len(support_words) == 0 or overlap >= 1

            if name_matches and support_grounded:
                verified_evidence.append(item.model_dump())
            else:
                rejected_evidence.append(item.model_dump())

        calibrated_confidence = self._calibrate_confidence(
            requested_confidence=parsed.confidence.lower(),
            verified_count=len(verified_evidence),
            rejected_count=len(rejected_evidence),
            retrieved_projects=retrieved_projects,
            retrieved_skills=retrieved_skills,
        )

        validated_response = {
            "answer": parsed.answer,
            "evidence": verified_evidence,
            "missing_evidence": parsed.missing_evidence,
            "confidence": calibrated_confidence,
        }

        return {
            "response": validated_response,
            "validation": {
                "is_grounded": len(rejected_evidence) == 0 and len(verified_evidence) > 0,
                "verified_count": len(verified_evidence),
                "rejected_count": len(rejected_evidence),
                "rejected_evidence": rejected_evidence,
                "original_confidence": parsed.confidence,
                "calibrated_confidence": calibrated_confidence,
            },
        }

    def _calibrate_confidence(
        self,
        requested_confidence: str,
        verified_count: int,
        rejected_count: int,
        retrieved_projects: list[dict],
        retrieved_skills: list[dict],
    ) -> str:
        all_items = retrieved_projects + retrieved_skills
        if not all_items:
            return "low"

        top_similarity = max(
            (item.get("similarity", 0.0) for item in all_items),
            default=0.0,
        )

        if top_similarity < 0.35 or rejected_count > verified_count:
            return "low"

        if top_similarity >= 0.65 and requested_confidence == "high":
            return "high"

        if top_similarity >= 0.45:
            return "medium" if requested_confidence == "low" else min(
                requested_confidence if requested_confidence in self.VALID_CONFIDENCE else "medium",
                "high",
                key=lambda level: {"low": 0, "medium": 1, "high": 2}[level],
            )

        return "low"
