from pydantic import BaseModel, Field


class CareerPreferences(BaseModel):
    user_id: str
    preferred_locations: list[str] = Field(default_factory=list)
    remote_only: bool = False
    min_salary: int | None = None
    industries: list[str] = Field(default_factory=list)
