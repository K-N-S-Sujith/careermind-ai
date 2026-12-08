from agents.resume_agent import ResumeAgent
from agents.job_agent import JobAgent
from agents.matching_agent import MatchingAgent
from agents.career_advisor_agent import CareerAdvisorAgent


class AgentOrchestrator:
    """Coordinates Resume, Job, Matching, and Career Advisor agents."""

    def __init__(self, use_llm: bool = False):
        self.resume_agent = ResumeAgent(use_llm=use_llm)
        self.job_agent = JobAgent(use_llm=use_llm)
        self.matching_agent = MatchingAgent(use_llm=use_llm)
        self.advisor_agent = CareerAdvisorAgent(use_llm=use_llm)

    def evaluate_candidate_for_job(self, candidate_data: dict, job_data: dict) -> dict:
        """Run the full multi-agent evaluation workflow."""
        resume_analysis = self.resume_agent.run(candidate_data)
        job_analysis = self.job_agent.run(job_data)

        match_result = self.matching_agent.run(
            {
                "candidate_skills": resume_analysis["skills"],
                "required_skills": job_analysis["required_skills"],
                "optional_skills": job_analysis["optional_skills"],
            }
        )

        advice = self.advisor_agent.run(
            {
                "job_title": job_analysis["title"],
                "missing_required_skills": match_result["missing_required_skills"],
                "missing_optional_skills": match_result["missing_optional_skills"],
            }
        )

        return {
            "candidate_analysis": resume_analysis,
            "job_analysis": job_analysis,
            "match_result": match_result,
            "career_advice": advice,
        }
