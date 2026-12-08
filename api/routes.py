import json
from pathlib import Path

from fastapi import Depends, FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse

from api.dependencies import (
    get_current_user_id,
    get_job_fetcher,
    get_memory_manager,
    get_orchestrator,
)
from api.schemas import AskRequest, MatchRequest, ProfileRequest
from config import BASE_DIR, PROCESSED_DIR, SUPPORTED_EXTENSIONS, UPLOAD_DIR
from job_discovery.job_analyzer import JobAnalyzer
from job_discovery.job_normalizer import JobNormalizer
from job_discovery.job_storage import JobStorage
from main import process_resume
from memory.user_profile import UserProfile
from rag.rag_pipeline import RAGPipeline
from vector_store.indexer import ResumeIndexer

app = FastAPI(title="CareerMind AI", version="1.0.0")


@app.on_event("startup")
def seed_jobs_on_startup():
    """Ensure ChromaDB has job descriptions ready even before a resume is uploaded."""
    try:
        JobStorage().seed_default_jobs()
    except Exception:
        pass


@app.get("/")
def root():
    frontend_file = BASE_DIR / "frontend" / "index.html"
    if frontend_file.exists():
        return FileResponse(frontend_file)

    return {
        "service": "CareerMind AI",
        "status": "running",
        "docs": "/docs",
        "health": "/health",
        "endpoints": [
            "/upload-resume",
            "/ask",
            "/jobs",
            "/match",
            "/profile",
        ],
    }


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "CareerMind AI"}


@app.post("/upload-resume")
async def upload_resume(
    candidate_id: str = Form("sujith"),
    file: UploadFile = File(...),
):
    """Upload a PDF or DOCX resume, parse it, and index it into ChromaDB."""
    filename = Path(file.filename or "").name
    suffix = Path(filename).suffix.lower()

    if suffix not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported",
        )

    save_path = UPLOAD_DIR / filename
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    save_path.write_bytes(content)

    try:
        parsed = process_resume(str(save_path))
    except Exception as error:
        raise HTTPException(status_code=400, detail=str(error))

    analysis_path = PROCESSED_DIR / "resume_analysis.json"
    with open(analysis_path, "w", encoding="utf-8") as out_file:
        json.dump(parsed, out_file, indent=4, ensure_ascii=False)

    indexer = ResumeIndexer()
    index_summary = indexer.index_from_analysis_file(
        analysis_path=str(analysis_path),
        candidate_id=candidate_id,
    )

    return {
        "status": "uploaded_and_indexed",
        "filename": filename,
        "candidate_id": candidate_id,
        "projects_indexed": index_summary["projects_indexed"],
        "skills_indexed": index_summary["skills_indexed"],
        "sections_found": list(parsed["sections"].keys()),
    }


@app.post("/ask")
def ask_resume_question(
    request: AskRequest,
    memory=Depends(get_memory_manager),
):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty")

    pipeline = RAGPipeline(candidate_id=request.candidate_id)
    result = pipeline.ask(request.query)

    memory.add_interaction(request.candidate_id, "user", request.query)
    memory.add_interaction(
        request.candidate_id,
        "assistant",
        result["response"].get("answer", ""),
    )
    return result


@app.get("/jobs")
def list_jobs(
    query: str = "",
    location: str | None = None,
    limit: int = 10,
    fetcher=Depends(get_job_fetcher),
):
    jobs = fetcher.fetch_jobs(query=query, location=location, limit=limit)
    return {"jobs": [job.model_dump() for job in jobs]}


@app.post("/match")
def match_candidate_to_job(
    request: MatchRequest,
    fetcher=Depends(get_job_fetcher),
    orchestrator=Depends(get_orchestrator),
):
    jobs = fetcher.fetch_jobs()
    target_job = next((job for job in jobs if job.job_id == request.job_id), None)
    if not target_job:
        raise HTTPException(status_code=404, detail=f"Job '{request.job_id}' not found")

    analyzer = JobAnalyzer(use_llm=False)
    normalizer = JobNormalizer()
    normalized_job = normalizer.normalize(target_job, analyzer.analyze_job(target_job))

    return orchestrator.evaluate_candidate_for_job(
        candidate_data={
            "candidate_id": request.candidate_id,
            "skills": request.skills,
            "projects": request.projects,
        },
        job_data=normalized_job.model_dump(),
    )


@app.post("/profile")
def save_profile(
    request: ProfileRequest,
    current_user: str = Depends(get_current_user_id),
    memory=Depends(get_memory_manager),
):
    if request.user_id != current_user:
        raise HTTPException(status_code=403, detail="Access denied for this user")

    profile = UserProfile.model_validate(request.model_dump())
    memory.save_profile(profile)
    return {"status": "saved", "profile": profile.model_dump()}


@app.get("/profile/{user_id}")
def get_profile(
    user_id: str,
    current_user: str = Depends(get_current_user_id),
    memory=Depends(get_memory_manager),
):
    if user_id != current_user:
        raise HTTPException(status_code=403, detail="Access denied for this user")

    profile = memory.get_profile(user_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile.model_dump()
