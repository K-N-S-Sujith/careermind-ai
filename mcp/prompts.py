def build_resume_review_prompt(candidate_id: str, target_role: str) -> str:
    return (
        f"Review candidate '{candidate_id}' for the role '{target_role}'. "
        "Cite only verified project and skill evidence from the resume."
    )


def build_job_match_prompt(candidate_id: str, job_title: str) -> str:
    return (
        f"Compare candidate '{candidate_id}' against '{job_title}'. "
        "List matched skills, missing required skills, and next steps."
    )


MCP_PROMPT_REGISTRY = {
    "resume_review": {
        "description": "Prompt template for reviewing a candidate's resume.",
        "handler": build_resume_review_prompt,
    },
    "job_match": {
        "description": "Prompt template for evaluating candidate-job fit.",
        "handler": build_job_match_prompt,
    },
}
