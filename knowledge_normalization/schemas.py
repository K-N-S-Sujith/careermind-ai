
from pydantic import BaseModel, Field
from typing import Optional


class SkillEvidence(BaseModel):
    skill_name: str
    category: str
    evidence: str


class ProjectKnowledge(BaseModel):
    project_name: str
    project_summary: str
    domain: str
    project_type: str

    technical_skills: list[str] = Field(default_factory=list)
    capabilities: list[str] = Field(default_factory=list)
    experience_categories: list[str] = Field(default_factory=list)

    source_text: str
    source_evidence: list[str] = Field(default_factory=list)


class CandidateKnowledge(BaseModel):
    candidate_id: str
    candidate_name: Optional[str] = None

    skills: list[SkillEvidence] = Field(default_factory=list)
    projects: list[ProjectKnowledge] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
