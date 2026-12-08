from pydantic import BaseModel, Field


class JobPosting(BaseModel):
    job_id: str
    title: str
    company: str
    location: str = "Remote"
    raw_description: str
    source: str = "local"
    url: str = ""


class NormalizedJob(BaseModel):
    job_id: str
    title: str
    company: str
    location: str = "Remote"
    experience_level: str = "Entry Level"
    summary: str
    required_skills: list[str] = Field(default_factory=list)
    optional_skills: list[str] = Field(default_factory=list)
    responsibilities: list[str] = Field(default_factory=list)
    source: str = "local"
