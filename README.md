# CareerMind AI

AI-powered resume analysis, evidence-grounded RAG Q&A, job discovery, multi-agent job matching, MCP tools, and persistent career memory.

## Architecture Overview

1. **Document Intelligence (`document_intelligence/`)**: Extracts text and sections from PDF/DOCX resumes.
2. **Knowledge Normalization (`knowledge_normalization/`)**: Normalizes projects, skills, and job descriptions with Pydantic schemas.
3. **Embeddings (`embeddings/`)**: Encodes resumes and jobs using Sentence Transformers (`all-MiniLM-L6-v2`).
4. **Vector Database (`vector_store/`)**: Stores and retrieves candidate projects, skills, and jobs in ChromaDB.
5. **RAG Pipeline (`rag/`)**: Retrieves evidence, manages token budgets, generates answers via Groq, and validates evidence + confidence.
6. **Job Discovery (`job_discovery/`)**: Fetches, parses, analyzes, normalizes, and stores job postings.
7. **AI Agents (`agents/`)**: Resume, Job, Matching, and Career Advisor agents coordinated by `AgentOrchestrator`.
8. **MCP Integration (`mcp/`)**: Exposes tools, resources, and prompts through a lightweight MCP server.
9. **Persistent Memory (`memory/`)**: Short-term conversation buffer and long-term profile/preferences storage.
10. **API & Evaluation (`api/`, `evaluation/`)**: FastAPI endpoints and retrieval/matching/RAG evaluators.

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
pytest
uvicorn api.routes:app --reload
```
