from pydantic import BaseModel, Field


class ApprovalRequest(BaseModel):
    approved_by: str = Field(..., examples=["analyst@example.com"])
    decision: str = Field(..., pattern="^(approved|rejected)$")
    notes: str | None = None


class ReportResponse(BaseModel):
    id: str
    ticker: str
    company_name: str
    status: str
    executive_summary: str
    payload: dict
    approved_by: str | None = None
    approval_notes: str | None = None
