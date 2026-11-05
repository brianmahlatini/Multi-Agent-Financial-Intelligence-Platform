from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Report, ReportStatus
from app.db.session import get_db
from app.schemas.report import ApprovalRequest, ReportResponse
from app.services.audit import audit_event

router = APIRouter()


@router.get("/reports", response_model=list[ReportResponse])
def list_reports(db: Session = Depends(get_db)) -> list[ReportResponse]:
    reports = db.scalars(select(Report).order_by(Report.created_at.desc())).all()
    return [to_response(report) for report in reports]


@router.get("/reports/{report_id}", response_model=ReportResponse)
def get_report(report_id: str, db: Session = Depends(get_db)) -> ReportResponse:
    report = db.get(Report, report_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")
    return to_response(report)


@router.post("/reports/{report_id}/approve", response_model=ReportResponse)
def approve_report(report_id: str, payload: ApprovalRequest, db: Session = Depends(get_db)) -> ReportResponse:
    report = db.get(Report, report_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Report not found")

    report.status = ReportStatus(payload.decision)
    report.approved_by = payload.approved_by
    report.approval_notes = payload.notes
    db.commit()
    db.refresh(report)

    audit_event(
        "report.approval_decision",
        {"report_id": report.id, "decision": payload.decision, "approved_by": payload.approved_by},
    )
    return to_response(report)


def to_response(report: Report) -> ReportResponse:
    return ReportResponse(
        id=report.id,
        ticker=report.ticker,
        company_name=report.company_name,
        status=report.status.value,
        executive_summary=report.executive_summary,
        payload=report.payload,
        approved_by=report.approved_by,
        approval_notes=report.approval_notes,
    )
