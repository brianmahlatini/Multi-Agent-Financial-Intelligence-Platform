from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.agents.graph import run_analysis_graph
from app.db.models import Report
from app.db.session import get_db
from app.schemas.analysis import AnalysisRequest, AnalysisResponse
from app.services.audit import audit_event

router = APIRouter()


@router.post("/analyses", response_model=AnalysisResponse, status_code=201)
def create_analysis(payload: AnalysisRequest, db: Session = Depends(get_db)) -> AnalysisResponse:
    audit_event("analysis.requested", {"ticker": payload.ticker, "years": payload.years})
    result = run_analysis_graph(payload)

    report = Report(
        ticker=payload.ticker.upper(),
        company_name=payload.company_name,
        executive_summary=result["executive_summary"],
        payload=result,
    )
    db.add(report)
    db.commit()
    db.refresh(report)

    audit_event("report.created", {"report_id": report.id, "ticker": report.ticker})

    return AnalysisResponse(
        report_id=report.id,
        ticker=report.ticker,
        status=report.status.value,
        executive_summary=report.executive_summary,
        ratios=result["ratios"],
        trends=result["trends"],
        risks=result["risks"],
        citations=result["citations"],
    )
