from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):
    ticker: str = Field(..., min_length=1, max_length=16, examples=["ACME"])
    company_name: str = Field(..., min_length=1, examples=["Acme Holdings"])
    years: list[int] = Field(default_factory=lambda: [2023, 2024, 2025], min_length=2)
    focus_areas: list[str] = Field(default_factory=lambda: ["liquidity", "profitability", "leverage", "growth"])


class Citation(BaseModel):
    title: str
    url: str
    publisher: str
    accessed_at: str


class FinancialStatement(BaseModel):
    year: int
    revenue: float
    gross_profit: float
    operating_income: float
    net_income: float
    total_assets: float
    total_liabilities: float
    shareholders_equity: float
    current_assets: float
    current_liabilities: float
    operating_cash_flow: float
    capital_expenditure: float


class AnalysisResponse(BaseModel):
    report_id: str
    ticker: str
    status: str
    executive_summary: str
    ratios: dict
    trends: dict
    risks: list[dict]
    citations: list[Citation]
