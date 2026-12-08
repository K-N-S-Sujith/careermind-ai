# CareerMind AI — Complete Project Understanding Guide

This guide explains **what CareerMind AI does**, **how all 10 phases connect together**, and **how to explain the project clearly in interviews**.

---

## 1. What Is CareerMind AI? (30-Second Pitch)

CareerMind AI is an AI-powered career assistant that:
1. Reads a candidate's **PDF or DOCX resume** and extracts structured skills and projects.
2. Converts that knowledge into **embeddings (vectors)** and stores them in **ChromaDB**.
3. Uses **RAG (Retrieval-Augmented Generation)** with **Groq LLMs** to answer questions grounded strictly in resume evidence—preventing hallucinations.
4. Discovers and normalizes **job descriptions** into required vs. optional skills.
5. Runs **specialized AI Agents** (Resume, Job, Matching, Career Advisor) to score job fit and recommend skills to learn.
6. Exposes tools via **MCP (Model Context Protocol)**, remembers user profiles/history in **Persistent Memory**, and serves everything through a **FastAPI backend + Web UI + Docker**.

---

## 2. How Everything Connects (Architecture Flow)

```mermaid
flowchart TD
    A["Resume PDF / DOCX"] --> B["Phase 1: Document Intelligence"]
    B --> C["Phase 2: Knowledge Normalization"]
    C --> D["Phase 3: Embeddings (all-MiniLM-L6-v2)"]
    D --> E["Phase 4: Vector Store (ChromaDB)"]

    F["Job Sources"] --> G["Phase 6: Job Discovery"]
    G --> E

    E --> H["Phase 5: RAG Pipeline (Retriever -> Context -> Groq -> EvidenceValidator)"]
    E --> I["Phase 7: AI Agents (Resume, Job, Matching, Advisor)"]
    I --> J["Phase 8: MCP Server (Tools, Resources, Prompts)"]

    K["Phase 9: Persistent Memory (Short-Term + SQLite/Postgres)"] --> L["Phase 10: FastAPI + Frontend UI + Evaluation"]
    H --> L
    I --> L
```

---

## 3. Folder-by-Folder Walkthrough (Phases 1 to 10)

### Phase 1 — `document_intelligence/` (Reading Resumes)
- **`pdf_parser.py`**: Uses PyMuPDF (`fitz`) to extract text from PDF files.
- **`docx_parser.py`**: Uses `python-docx` to extract text from Word documents.
- **`section_extractor.py`**: Cleans messy text and splits the resume into sections (`summary`, `skills`, `projects`, `experience`, `education`) and groups project lines into `project_candidates`.
- **Entry point**: `main.py` (`process_resume`).

### Phase 2 — `knowledge_normalization/` (Structuring Data)
- **`schemas.py`**: Pydantic models (`SkillEvidence`, `ProjectKnowledge`, `CandidateKnowledge`) that guarantee clean JSON structure.
- **`job_schemas.py`**: Pydantic models (`JobPosting`, `NormalizedJob`) for structured job descriptions.
- **`project_analyzer.py`** & **`skill_extractor.py`**: Call Groq LLM to turn raw resume text into structured JSON while preserving `source_text` as proof.

### Phase 3 — `embeddings/` (Text to Numbers)
- **`embedding_model.py`**: Uses `sentence-transformers/all-MiniLM-L6-v2` to convert projects, skills, and queries into normalized numerical vectors.
- **`similarity.py`**: Computes cosine similarity between vectors to rank semantic closeness.

### Phase 4 — `vector_store/` (Storing & Searching Vectors)
- **`collections.py`**: Defines the 3 ChromaDB collections:
  - `candidate_projects`
  - `candidate_skills`
  - `job_descriptions`
- **`chroma_manager.py`**: Wraps ChromaDB `PersistentClient` (`data/chroma_db/`) with `add_project`, `add_skill`, `add_job`, and `search_*` methods.
- **`indexer.py`**: `ResumeIndexer` takes parsed resume data (`resume_analysis.json` or `CandidateKnowledge`) and indexes all projects and skills into ChromaDB.

### Phase 5 — `rag/` (Evidence-Grounded Q&A)
- **`retriever.py`**: Encodes the user's question and fetches matching projects, skills, and job descriptions from ChromaDB.
- **`token_manager.py`**: Estimates token counts and trims context blocks so prompts stay within the token budget.
- **`context_builder.py`**: Formats retrieved projects, skills, and jobs into a clean context string.
- **`generator.py`**: Sends the context + question to Groq LLM and gets structured JSON (`answer`, `evidence`, `missing_evidence`, `confidence`).
- **`evidence_validator.py`**: Checks that every cited project/skill actually exists in the retrieved records and calibrates `confidence` (`high`, `medium`, `low`).
- **`rag_pipeline.py`**: Connects all steps: `Retriever -> ContextBuilder -> Generator -> EvidenceValidator`.

### Phase 6 — `job_discovery/` (Finding & Parsing Jobs)
- **`sources.py`**: Default job postings (`DEFAULT_JOB_SOURCES`).
- **`job_fetcher.py`**: Filters job postings by keyword and location.
- **`job_parser.py`**: Strips HTML tags and extracts title, company, and location.
- **`job_analyzer.py`**: Extracts `required_skills`, `optional_skills`, and `experience_level` (via Groq LLM or rule-based fallback).
- **`job_normalizer.py`**: Builds a clean `NormalizedJob` object.
- **`job_storage.py`**: Embeds jobs and stores/searches them in ChromaDB (`seed_default_jobs()` pre-loads jobs on API startup).

### Phase 7 — `agents/` (Multi-Agent Collaboration)
- **`base_agent.py`**: Shared base class (`BaseAgent`) for all agents.
- **`resume_agent.py`**: Summarizes candidate skills and projects.
- **`job_agent.py`**: Summarizes job required and optional skills.
- **`matching_agent.py`**: Computes a `match_score` (0–100%), matched skills, missing required skills, and recommendation (`Strong Match`, `Moderate Match`, `Low Match`).
- **`career_advisor_agent.py`**: Suggests priority skills to learn and resume improvements.
- **`orchestrator.py`**: `AgentOrchestrator` runs all 4 agents in sequence via `evaluate_candidate_for_job()`.

### Phase 8 — `mcp/` (Model Context Protocol)
- **`tools.py`**: Exposes callable tools (`search_job_sources`, `get_job_details`, `search_candidate_skills`, `get_candidate_project_evidence`, `compare_candidate_and_job`).
- **`resources.py`**: Exposes read-only resources (`career://jobs`, `career://candidate/resume_analysis`).
- **`prompts.py`**: Reusable prompt templates (`resume_review`, `job_match`).
- **`server.py`**: `MCPServer` handles `tools/list`, `tools/call`, `resources/list`, `resources/read`, `prompts/list`, and `prompts/get`.

### Phase 9 — `memory/` (Short-Term & Long-Term Memory)
- **`short_term.py`**: Keeps the last *N* conversation messages per user in memory.
- **`long_term.py`**: Persists `UserProfile`, `CareerPreferences`, and interaction logs in SQLite (`data/careermind_memory.db`) or PostgreSQL (`DATABASE_URL`).
- **`memory_manager.py`**: Unified interface combining short-term and long-term memory with strict `user_id` isolation.

### Phase 10 — `api/`, `frontend/`, `evaluation/`, & Docker
- **`api/routes.py`**: FastAPI server with:
  - `GET /` — Web UI (`frontend/index.html`)
  - `POST /upload-resume` — Upload PDF/DOCX, parse, and index into ChromaDB
  - `POST /ask` — Run RAG Q&A and log conversation
  - `GET /jobs` — Search available jobs
  - `POST /match` — Run multi-agent job matching
  - `POST /profile` & `GET /profile/{user_id}` — User-isolated profile storage (requires `X-User-Id` header)
- **`evaluation/`**: `RetrievalEvaluator`, `MatchingEvaluator`, and `RAGEvaluator` to measure system accuracy.
- **`Dockerfile` & `docker-compose.yml`**: Containerizes the FastAPI app and PostgreSQL database.

---

## 4. Quick Commands Cheat Sheet

```powershell
# Activate environment
.\.venv\Scripts\Activate.ps1

# Start Web UI + API server (http://127.0.0.1:8000)
uvicorn api.routes:app --reload

# Run CLI resume parser
python main.py Sujith__Resume.pdf

# Check ChromaDB collections
python check_vector_db.py

# Run CLI RAG chat
python main_rag.py

# Run all automated tests
pytest -v
```
