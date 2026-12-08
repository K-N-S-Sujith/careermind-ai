from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    candidate_id: str
    query: str


class MatchRequest(BaseModel):
    candidate_id: str
    skills: list[str] = Field(default_factory=list)
    projects: list[dict] = Field(default_factory=list)
    job_id: str


class ProfileRequest(BaseModel):
    user_id: str
    name: str = ""
    email: str = ""
    target_roles: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    experience_years: float = 0.0
