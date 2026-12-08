from pydantic import BaseModel, Field


class EvidenceItem(BaseModel):
    project_name: str
    support: str


class RAGResponse(BaseModel):
    answer: str
    evidence: list[EvidenceItem] = Field(default_factory=list)
    missing_evidence: list[str] = Field(default_factory=list)
    confidence: str = "low"
