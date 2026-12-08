from evaluation.evaluation_dataset import MATCHING_BENCHMARK
from evaluation.matching_evaluator import MatchingEvaluator
from job_discovery.job_analyzer import JobAnalyzer
from job_discovery.job_fetcher import JobFetcher
from job_discovery.job_normalizer import JobNormalizer
from mcp.server import create_mcp_server
from agents.orchestrator import AgentOrchestrator


def test_full_career_matching_and_evaluation_flow():
    # 1. Discover jobs
    fetcher = JobFetcher()
    jobs = fetcher.fetch_jobs(query="Backend")
    assert len(jobs) >= 1

    # 2. Analyze and normalize the first job
    analyzer = JobAnalyzer(use_llm=False)
    normalizer = JobNormalizer()
    normalized = normalizer.normalize(jobs[0], analyzer.analyze_job(jobs[0]))

    # 3. Run multi-agent orchestration
    orchestrator = AgentOrchestrator()
    result = orchestrator.evaluate_candidate_for_job(
        candidate_data={
            "candidate_id": "sujith",
            "skills": ["Python", "FastAPI", "PostgreSQL", "Git"],
            "projects": [],
        },
        job_data=normalized.model_dump(),
    )
    assert result["match_result"]["match_score"] > 0

    # 4. Verify MCP server can also run job comparison
    mcp = create_mcp_server()
    mcp_res = mcp.call_tool(
        "compare_candidate_and_job",
        {
            "candidate_skills": ["Python", "FastAPI", "PostgreSQL", "Git"],
            "job_id": normalized.job_id,
        },
    )
    assert mcp_res["job_id"] == normalized.job_id

    # 5. Evaluate matching quality
    evaluator = MatchingEvaluator()
    eval_report = evaluator.evaluate(MATCHING_BENCHMARK)
    assert eval_report["accuracy"] == 1.0
