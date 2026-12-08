from pydantic import BaseModel, Field


class UserProfile(BaseModel):
    user_id: str
    name: str = ""
    email: str = ""
    target_roles: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    experience_years: float = 0.0
