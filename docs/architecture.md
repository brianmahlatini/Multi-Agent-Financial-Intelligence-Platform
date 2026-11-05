# Architecture

The platform separates agent reasoning, deterministic analytics, API contracts, persistence, and the user interface.

## Request Flow

1. A user submits a company analysis request from React or the API.
2. FastAPI creates an audit entry and invokes the analysis graph.
3. The graph passes shared state through specialized agents.
4. Financial ratios, growth rates, and trend signals are calculated in Python.
5. A report draft is created with citations and risk notes.
6. The report remains pending until a human approves or rejects it.

## Agent Boundaries

- Research Agent owns external context and citations.
- Data Agent owns statement normalization and data quality checks.
- Analyst Agent owns numerical calculations.
- Risk Agent owns risk flags and confidence scoring.
- Report Agent owns executive narrative and approval payloads.

## Persistence

PostgreSQL stores reports, approvals, and audit metadata. The Docker stack uses `pgvector/pgvector` so the same database can support semantic retrieval for document QA and filing search.

## RAG Extension Point

`backend/app/services/vector_store.py` exposes a minimal interface for document indexing and retrieval. The demo implementation is intentionally simple, but the API boundary is compatible with a production vector database implementation.
