from fastapi import Header, HTTPException

from agents.orchestrator import AgentOrchestrator
from job_discovery.job_fetcher import JobFetcher
from memory.memory_manager import MemoryManager


_memory_manager = MemoryManager()
_orchestrator = AgentOrchestrator()
_job_fetcher = JobFetcher()


def get_memory_manager() -> MemoryManager:
    return _memory_manager


def get_orchestrator() -> AgentOrchestrator:
    return _orchestrator


def get_job_fetcher() -> JobFetcher:
    return _job_fetcher


def get_current_user_id(x_user_id: str | None = Header(default=None)) -> str:
    """Simple header-based user identification for user isolation."""
    if not x_user_id or not x_user_id.strip():
        raise HTTPException(status_code=401, detail="Missing X-User-Id header")
    return x_user_id.strip()
