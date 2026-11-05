from typing import Any, TypedDict

from app.schemas.analysis import AnalysisRequest, FinancialStatement


class AnalysisState(TypedDict, total=False):
    request: AnalysisRequest
    research_notes: list[dict[str, Any]]
    citations: list[dict[str, str]]
    statements: list[FinancialStatement]
    ratios: dict[str, Any]
    trends: dict[str, Any]
    risks: list[dict[str, Any]]
    executive_summary: str
    report_sections: dict[str, Any]
