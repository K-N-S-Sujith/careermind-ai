import hashlib
import json
from pathlib import Path

import chromadb

from vector_store.collections import (
    CANDIDATE_PROJECTS,
    CANDIDATE_SKILLS,
    JOB_DESCRIPTIONS,
)


class ChromaManager:

    def __init__(self, persist_directory="data/chroma_db"):

        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)

        self.client = chromadb.PersistentClient(
            path=str(self.persist_directory)
        )

    def get_collection(self, collection_name):

        if collection_name not in {
            CANDIDATE_PROJECTS,
            CANDIDATE_SKILLS,
            JOB_DESCRIPTIONS,
        }:
            raise ValueError("Unknown collection name")

        return self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    @staticmethod
    def _create_project_id(candidate_id, project_name, source_text):

        raw_id = f"{candidate_id}:{project_name}:{source_text}"

        return hashlib.sha256(
            raw_id.encode("utf-8")
        ).hexdigest()

    @staticmethod
    def _create_id(prefix, *parts):

        raw_id = ":".join([prefix, *[str(part) for part in parts]])

        return hashlib.sha256(
            raw_id.encode("utf-8")
        ).hexdigest()

    def add_project(self, project, embedding, candidate_id):

        collection = self.get_collection(CANDIDATE_PROJECTS)

        project_id = self._create_project_id(
            candidate_id,
            project.project_name,
            project.source_text
        )

        document = f"""
        Project Name: {project.project_name}
        Summary: {project.project_summary}
        Domain: {project.domain}
        Project Type: {project.project_type}
        Technical Skills: {", ".join(project.technical_skills)}
        Capabilities: {", ".join(project.capabilities)}
        Experience Categories: {", ".join(project.experience_categories)}
        """

        metadata = {
            "candidate_id": candidate_id,
            "project_name": project.project_name,
            "domain": project.domain,
            "project_type": project.project_type,
            "technical_skills": json.dumps(project.technical_skills),
            "source_text": project.source_text
        }

        collection.upsert(
            ids=[project_id],
            embeddings=[embedding.tolist()],
            documents=[document.strip()],
            metadatas=[metadata]
        )

        return project_id

    def add_skill(self, skill, embedding, candidate_id):

        collection = self.get_collection(CANDIDATE_SKILLS)

        skill_id = self._create_id(
            "skill",
            candidate_id,
            skill.skill_name,
            skill.category,
        )

        document = (
            f"Skill: {skill.skill_name}\n"
            f"Category: {skill.category}\n"
            f"Evidence: {skill.evidence}"
        )

        metadata = {
            "candidate_id": candidate_id,
            "skill_name": skill.skill_name,
            "category": skill.category,
            "evidence": skill.evidence,
        }

        collection.upsert(
            ids=[skill_id],
            embeddings=[embedding.tolist()],
            documents=[document],
            metadatas=[metadata],
        )

        return skill_id

    def add_job(self, job, embedding):

        collection = self.get_collection(JOB_DESCRIPTIONS)

        job_id = self._create_id("job", job.job_id, job.title, job.company)

        document = (
            f"Title: {job.title}\n"
            f"Company: {job.company}\n"
            f"Location: {job.location}\n"
            f"Summary: {job.summary}\n"
            f"Required Skills: {', '.join(job.required_skills)}\n"
            f"Optional Skills: {', '.join(job.optional_skills)}"
        )

        metadata = {
            "job_id": job.job_id,
            "title": job.title,
            "company": job.company,
            "location": job.location,
            "experience_level": job.experience_level,
            "required_skills": json.dumps(job.required_skills),
            "optional_skills": json.dumps(job.optional_skills),
        }

        collection.upsert(
            ids=[job_id],
            embeddings=[embedding.tolist()],
            documents=[document],
            metadatas=[metadata],
        )

        return job_id

    def _query_collection(self, collection_name, query_embedding, n_results=3, filters=None):

        collection = self.get_collection(collection_name)

        if collection.count() == 0:
            return []

        results = collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=min(n_results, collection.count()),
            where=filters,
            include=["documents", "metadatas", "distances"]
        )

        formatted_results = []

        for i in range(len(results["ids"][0])):
            metadata = results["metadatas"][0][i]
            distance = results["distances"][0][i]

            formatted_results.append({
                "id": results["ids"][0][i],
                "document": results["documents"][0][i],
                "metadata": metadata,
                "distance": distance,
                "similarity": 1 - distance
            })

        return formatted_results

    def search_projects(
        self,
        query_embedding,
        n_results=3,
        candidate_id=None
    ):

        filters = {"candidate_id": candidate_id} if candidate_id else None

        return self._query_collection(
            collection_name=CANDIDATE_PROJECTS,
            query_embedding=query_embedding,
            n_results=n_results,
            filters=filters,
        )

    def search_skills(
        self,
        query_embedding,
        n_results=5,
        candidate_id=None
    ):

        filters = {"candidate_id": candidate_id} if candidate_id else None

        return self._query_collection(
            collection_name=CANDIDATE_SKILLS,
            query_embedding=query_embedding,
            n_results=n_results,
            filters=filters,
        )

    def search_jobs(
        self,
        query_embedding,
        n_results=5,
        experience_level=None
    ):

        filters = {"experience_level": experience_level} if experience_level else None

        return self._query_collection(
            collection_name=JOB_DESCRIPTIONS,
            query_embedding=query_embedding,
            n_results=n_results,
            filters=filters,
        )
