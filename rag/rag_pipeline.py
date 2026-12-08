from rag.retriever import Retriever
from rag.context_builder import ContextBuilder
from rag.generator import Generator
from rag.evidence_validator import EvidenceValidator


class RAGPipeline:

    def __init__(self, candidate_id):

        self.retriever = Retriever(
            candidate_id=candidate_id,
            n_results=3
        )

        self.context_builder = ContextBuilder(
            max_context_chars=6000
        )

        self.generator = Generator()
        self.validator = EvidenceValidator()

    def ask(self, query):

        # Step 1: Retrieve relevant candidate projects, skills, and job descriptions
        retrieved_projects = self.retriever.retrieve(query)
        retrieved_skills = []
        if hasattr(self.retriever, "retrieve_skills"):
            skills_result = self.retriever.retrieve_skills(query)
            if isinstance(skills_result, list):
                retrieved_skills = skills_result

        retrieved_jobs = []
        if hasattr(self.retriever, "retrieve_jobs"):
            jobs_result = self.retriever.retrieve_jobs(query)
            if isinstance(jobs_result, list):
                retrieved_jobs = jobs_result

        # Step 2: Build context
        try:
            context = self.context_builder.build_context(
                retrieved_projects,
                retrieved_skills=retrieved_skills,
                retrieved_jobs=retrieved_jobs,
            )
        except TypeError:
            context = self.context_builder.build_context(retrieved_projects)

        # Step 3: Generate answer
        raw_answer = self.generator.generate(
            query=query,
            context=context
        )

        # Step 4: Validate evidence and calibrate confidence
        validated = self.validator.validate(
            response=raw_answer,
            retrieved_projects=retrieved_projects,
            retrieved_skills=retrieved_skills,
        )

        return {
            "query": query,
            "retrieved_projects": [
                result["metadata"].get("project_name")
                for result in retrieved_projects
            ],
            "retrieved_skills": [
                result["metadata"].get("skill_name")
                for result in retrieved_skills
            ],
            "retrieved_jobs": [
                result["metadata"].get("title")
                for result in retrieved_jobs
            ],
            "context": context,
            "response": validated["response"],
            "validation": validated["validation"],
        }
