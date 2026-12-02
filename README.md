# Multi-Agent Financial Intelligence Platform

> **📌 Portfolio version:** this project is a portfolio version of the kind of system I build for companies. Client data is confidential and can't be shared publicly, so it is built on non-confidential data that mirrors a real business scenario — the data used is described in this README.

Multi-Agent Financial Intelligence Platform is a production-style AI analyst workspace for company research, financial statement analysis, risk review, and executive report generation. It coordinates specialized agents for research, data processing, ratio analysis, risk detection, and approval-ready reporting.

The application is built as three containerized services:

- `backend`: FastAPI API, LangGraph-style agent workflow, SQLAlchemy persistence, deterministic financial calculations, source citations, audit logs, and approval workflow.
- `frontend`: React, TypeScript, Vite, and Plotly analyst dashboard for submitting company reviews, viewing ratios, inspecting risks, and reading cited report drafts.
- `postgres`: PostgreSQL with pgvector-ready image for reports, approvals, audit metadata, and future RAG retrieval.

## Highlights

- Multi-agent workflow for research, data normalization, financial analysis, risk review, and report generation.
- Financial ratios and trends calculated with Python, Pandas, and NumPy instead of LLM guesses.
- Source citation payloads attached to generated analysis results.
- Human approval or rejection flow before report finalization.
- Historical comparisons across multiple financial years.
- JSONL audit logging for traceability of requests, report creation, and approval decisions.
- PostgreSQL persistence with SQLite-compatible local development path.
- RAG-ready vector store boundary for future document and filing retrieval.
- React dashboard with separated API client, analytics visualization, risk queue, and citation views.
- Dockerized backend, frontend, and database with one-command local startup.

## Screenshots

Add screenshots to `docs/screenshots/` after running the app:

- Analyst dashboard
- Company analysis form
- Ratio and trend charts
- Risk review panel
- Source citation list
- Human approval workflow

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | React, TypeScript, Vite, Plotly, CSS |
| Backend | FastAPI, Uvicorn, Pydantic |
| Agent Workflow | LangGraph-compatible graph orchestration |
| Analytics | Pandas, NumPy |
| Database | PostgreSQL, SQLAlchemy, pgvector-ready image |
| RAG Boundary | In-memory vector store interface, replaceable with pgvector |
| Runtime | Docker, Docker Compose |
| Language Models | OpenAI-ready configuration with deterministic demo mode |

## System Flow

1. An analyst submits a company ticker, company name, historical years, and focus areas.
2. The Research Agent prepares company context and citation records.
3. The Data Agent normalizes financial statements into typed records.
4. The Analyst Agent calculates margins, returns, liquidity ratios, leverage ratios, free cash flow margin, and growth trends.
5. The Risk Agent checks liquidity, leverage, growth, cash flow, and data-quality signals.
6. The Report Agent creates an executive summary and structured report sections.
7. FastAPI stores the report draft as `pending`.
8. A human analyst approves or rejects the report.
9. Audit events are written for traceability.

## Project Structure

```text
backend/
  app/
    agents/
      graph.py              # Multi-agent workflow orchestration
      research_agent.py     # Company context and citations
      data_agent.py         # Financial statement normalization
      analyst_agent.py      # Ratio and trend calculations
      risk_agent.py         # Risk signal detection
      report_agent.py       # Executive report drafting
      state.py              # Shared graph state contract
    api/
      routes/
        analyses.py         # Analysis creation endpoint
        health.py           # Health endpoint
        reports.py          # Report retrieval and approval endpoints
    core/
      config.py             # Environment-driven settings
    db/
      models.py             # SQLAlchemy report model
      session.py            # Engine, session, and database bootstrap
    schemas/
      analysis.py           # Analysis request and response contracts
      report.py             # Approval and report contracts
    services/
      audit.py              # JSONL audit logging
      financial_calculations.py
      financial_data.py
      vector_store.py       # RAG extension boundary
    main.py                 # FastAPI app setup
  tests/
    test_financial_calculations.py
  Dockerfile
  requirements.txt

frontend/
  src/
    lib/
      api.ts                # Backend API client
    App.tsx                 # Analyst dashboard
    main.tsx
    styles.css
  Dockerfile
  package.json
  vite.config.ts

infra/
  docker-compose.yml        # PostgreSQL, backend, and frontend services

docs/
  architecture.md
```

## Configuration

Create `.env` from `.env.example` for local configuration.

```env
APP_ENV=development
API_HOST=0.0.0.0
API_PORT=8000
DATABASE_URL=postgresql+psycopg://postgres:postgres@postgres:5432/financial_intelligence
FRONTEND_ORIGIN=http://localhost:5173
OPENAI_API_KEY=
LLM_MODEL=gpt-4.1-mini
ENABLE_LLM=false
AUDIT_LOG_PATH=/app/logs/audit.jsonl
```

Optional frontend environment:

```env
VITE_API_BASE_URL=http://localhost:8000/api
```

Do not commit real `.env` files. The repository ignores local secrets, virtual environments, node modules, generated reports, uploaded data, vector indexes, and build artifacts.

## Run With Docker

```bash
cp .env.example .env
docker compose -f infra/docker-compose.yml up --build
```

Open:

- Frontend dashboard: `http://localhost:5173`
- Backend health check: `http://localhost:8000/api/health`
- API docs: `http://localhost:8000/docs`

## Run Locally

### Backend

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Reference

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Backend health check |
| `POST` | `/api/analyses` | Run the multi-agent analysis workflow |
| `GET` | `/api/reports` | List generated reports |
| `GET` | `/api/reports/{report_id}` | Get one report |
| `POST` | `/api/reports/{report_id}/approve` | Approve or reject a pending report |

Example analysis request:

```bash
curl -X POST http://localhost:8000/api/analyses \
  -H "Content-Type: application/json" \
  -d "{\"ticker\":\"ACME\",\"company_name\":\"Acme Holdings\",\"years\":[2023,2024,2025]}"
```

Example approval request:

```bash
curl -X POST http://localhost:8000/api/reports/{report_id}/approve \
  -H "Content-Type: application/json" \
  -d "{\"approved_by\":\"analyst@example.com\",\"decision\":\"approved\",\"notes\":\"Reviewed calculations and citations.\"}"
```

## Agent Decision Policy

The platform does not finalize a report automatically. A generated report remains pending until a human reviewer approves or rejects it.

The workflow separates responsibilities:

- Research Agent owns source context and citations.
- Data Agent owns statement normalization.
- Analyst Agent owns calculations.
- Risk Agent owns threshold checks and review signals.
- Report Agent owns executive narrative and approval payloads.

Financial calculations are deterministic and implemented in Python. LLM usage is optional and should be limited to narrative drafting, summarization, and retrieval-augmented context once live provider keys are configured.

## Demo Scenarios

The deterministic demo mode supports recruiter-friendly analysis without paid data or LLM credentials:

- Multi-year revenue and net income trend review.
- Gross margin, operating margin, and net margin comparison.
- Current ratio and debt-to-equity monitoring.
- Free cash flow margin checks.
- Liquidity, leverage, growth, and cash flow risk signals.
- Approval-ready executive summaries with citations.

## Security Notes

- Never commit real API keys, brokerage credentials, or market-data credentials.
- Keep generated reports and uploaded financial files out of version control.
- Treat AI-generated narrative as draft content until reviewed by a human analyst.
- Use least-privilege database and service accounts in production.
- Persist agent decisions and approval events for auditability.
- Verify source filings before using any analysis for investment decisions.

## Implemented Capabilities

- Clean FastAPI backend with typed schemas and SQLAlchemy persistence.
- LangGraph-compatible multi-agent analysis graph.
- Deterministic financial statement demo generator.
- Pandas-based ratio and trend calculations.
- Risk detection across liquidity, leverage, growth, and cash flow.
- Report persistence with pending, approved, and rejected states.
- JSONL audit log service.
- React analyst dashboard with Plotly visualizations.
- Docker Compose for PostgreSQL, backend, and frontend.
- Backend smoke test for financial calculations.

## Future Improvements

- Connect SEC EDGAR, company filings, and market-data APIs.
- Replace the demo vector store with pgvector-backed document retrieval.
- Add document upload and RAG-based filing question answering.
- Add report export to PDF, DOCX, and HTML.
- Add role-based access control for analysts, reviewers, and administrators.
- Add OpenTelemetry traces for agent nodes and API requests.
- Add CI workflows for backend tests, frontend builds, and Docker image checks.
