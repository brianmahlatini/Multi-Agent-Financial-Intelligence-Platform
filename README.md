# Multi-Agent Financial Intelligence Platform

Senior-level LLM and multi-agent system for company research, financial statement analysis, risk review, and executive report generation.

The platform is designed for financial analysts who need cited research, deterministic financial calculations, historical comparisons, audit trails, and human approval before reports are finalized.

## Repository Navigation

- **Backend API:** `backend/`
- **Frontend app:** `frontend/`
- **Docker and infrastructure:** `infra/`
- **Generated reports:** `reports/`
- **Sample data:** `data/`
- **Architecture notes:** `docs/architecture.md`

## Agent Team

- **Research Agent:** gathers company context and source citations.
- **Data Agent:** normalizes financial statements into typed records.
- **Analyst Agent:** calculates ratios and trends in Python.
- **Risk Agent:** identifies liquidity, leverage, profitability, and data-quality risks.
- **Report Agent:** generates executive reports and queues them for approval.

## Technology Stack

- Python, FastAPI, Pydantic
- LangGraph-style agent orchestration
- PostgreSQL with pgvector-ready infrastructure
- Pandas and NumPy for financial analytics
- RAG-ready document ingestion interfaces
- React, TypeScript, Plotly
- Docker Compose

## Quick Start

```bash
cp .env.example .env
docker compose -f infra/docker-compose.yml up --build
```

Then open:

- API: `http://localhost:8000/docs`
- Frontend: `http://localhost:5173`

## Local Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Local Frontend

```bash
cd frontend
npm install
npm run dev
```

## Example API Flow

```bash
curl -X POST http://localhost:8000/api/analyses \
  -H "Content-Type: application/json" \
  -d "{\"ticker\":\"ACME\",\"company_name\":\"Acme Holdings\",\"years\":[2023,2024,2025]}"
```

Approve a generated report:

```bash
curl -X POST http://localhost:8000/api/reports/{report_id}/approve \
  -H "Content-Type: application/json" \
  -d "{\"approved_by\":\"analyst@example.com\",\"decision\":\"approved\",\"notes\":\"Reviewed calculations and citations.\"}"
```

## Senior-Level Features

- Multi-agent orchestration with explicit state transitions.
- Source citations attached to research findings and report sections.
- Financial calculations performed by Pandas/NumPy, not guessed by the LLM.
- Human approval workflow before report finalization.
- Historical comparisons across requested years.
- JSONL audit logs for traceability.
- Dockerized backend, frontend, and PostgreSQL services.
- Clean component boundaries for future enterprise integrations.

## Project Structure

```text
backend/
  app/
    agents/       # Specialized agents and graph orchestration
    api/          # FastAPI route modules
    core/         # Settings and shared configuration
    db/           # Database models and session factory
    schemas/      # Request/response contracts
    services/     # Finance, RAG, audit, approval services
frontend/
  src/
    components/   # UI modules
    lib/          # API client
infra/
  docker-compose.yml
docs/
  architecture.md
```

## Notes

The app runs in deterministic demo mode by default so recruiters can evaluate the architecture without needing paid market-data or LLM keys. Set `ENABLE_LLM=true` and provide provider credentials to connect live LLM report drafting later.
