from rag.token_manager import TokenManager


class ContextBuilder:

    def __init__(self, max_context_chars=6000, max_tokens=1500):
        self.max_context_chars = max_context_chars
        self.token_manager = TokenManager(max_tokens=max_tokens)

    def build_context(self, retrieved_results, retrieved_skills=None, retrieved_jobs=None):

        retrieved_skills = retrieved_skills or []
        retrieved_jobs = retrieved_jobs or []

        if not retrieved_results and not retrieved_skills and not retrieved_jobs:
            return "No relevant candidate experience was found."

        blocks = []

        for index, result in enumerate(retrieved_results, start=1):

            metadata = result.get("metadata", {})
            project_name = metadata.get("project_name", "Unknown Project")
            domain = metadata.get("domain", "Not specified")
            project_type = metadata.get("project_type", "Not specified")
            document = result.get("document", "")
            source_text = metadata.get("source_text", "")

            project_context = f"""
PROJECT {index}: {project_name}

Domain: {domain}
Project Type: {project_type}

Project Information:
{document}

Original Resume Evidence:
{source_text}
""".strip()

            blocks.append(project_context)

        for index, skill in enumerate(retrieved_skills, start=1):

            metadata = skill.get("metadata", {})
            skill_name = metadata.get("skill_name", "Unknown Skill")
            category = metadata.get("category", "Not specified")
            evidence = metadata.get("evidence", "")

            skill_context = f"""
SKILL {index}: {skill_name}
Category: {category}
Resume Evidence: {evidence}
""".strip()

            blocks.append(skill_context)

        for index, job in enumerate(retrieved_jobs, start=1):

            metadata = job.get("metadata", {})
            title = metadata.get("title", "Unknown Role")
            company = metadata.get("company", "Unknown Company")
            location = metadata.get("location", "Remote")
            document = job.get("document", "")

            job_context = f"""
JOB {index}: {title} at {company} ({location})
{document}
""".strip()

            blocks.append(job_context)

        token_fitted = self.token_manager.fit_blocks(blocks)

        context_parts = []
        current_length = 0
        separator = "\n\n---\n\n"

        for block in token_fitted:
            extra_sep = len(separator) if context_parts else 0
            remaining_chars = self.max_context_chars - current_length - extra_sep

            if remaining_chars <= 0:
                break

            if len(block) > remaining_chars:
                block = block[:remaining_chars]

            context_parts.append(block)
            current_length += extra_sep + len(block)

        return separator.join(context_parts)
