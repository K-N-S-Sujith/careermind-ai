from rag.evidence_validator import EvidenceValidator


def test_validator_keeps_grounded_evidence():
    validator = EvidenceValidator()

    retrieved_projects = [
        {
            "document": "Built REST APIs using Spring Boot and PostgreSQL.",
            "metadata": {
                "project_name": "Smart Waste Collection",
                "source_text": "Developed backend REST APIs with Spring Boot."
            },
            "similarity": 0.78,
        }
    ]

    raw_response = {
        "answer": "The candidate built backend REST APIs.",
        "evidence": [
            {
                "project_name": "Smart Waste Collection",
                "support": "Developed backend REST APIs with Spring Boot."
            },
            {
                "project_name": "Fake Cloud Project",
                "support": "Managed Kubernetes clusters on AWS."
            },
        ],
        "missing_evidence": ["Kubernetes"],
        "confidence": "high",
    }

    result = validator.validate(raw_response, retrieved_projects)

    assert len(result["response"]["evidence"]) == 1
    assert result["response"]["evidence"][0]["project_name"] == "Smart Waste Collection"
    assert result["validation"]["rejected_count"] == 1
    assert result["response"]["confidence"] == "high"


def test_validator_calibrates_low_when_no_evidence():
    validator = EvidenceValidator()

    result = validator.validate(
        response={
            "answer": "No supporting evidence found.",
            "evidence": [],
            "missing_evidence": ["Docker"],
            "confidence": "high",
        },
        retrieved_projects=[],
    )

    assert result["response"]["confidence"] == "low"
    assert result["validation"]["is_grounded"] is False
