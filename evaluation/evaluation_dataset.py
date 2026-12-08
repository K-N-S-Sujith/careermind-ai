RETRIEVAL_BENCHMARK = [
    {
        "query": "REST APIs with Spring Boot",
        "expected_projects": ["Smart Waste Collection"],
    },
    {
        "query": "Machine learning and vector search",
        "expected_projects": ["CareerMind AI"],
    },
]

MATCHING_BENCHMARK = [
    {
        "candidate_skills": ["Python", "FastAPI", "PostgreSQL", "Docker", "Git"],
        "required_skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
        "optional_skills": ["Redis"],
        "expected_recommendation": "Strong Match",
    },
    {
        "candidate_skills": ["HTML", "CSS"],
        "required_skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
        "optional_skills": [],
        "expected_recommendation": "Low Match",
    },
]

RAG_BENCHMARK = [
    {
        "query": "Does the candidate have backend experience?",
        "expected_keywords": ["backend", "Spring Boot"],
    }
]
