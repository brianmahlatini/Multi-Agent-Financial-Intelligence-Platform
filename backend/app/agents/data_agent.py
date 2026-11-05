from app.agents.state import AnalysisState
from app.services.financial_data import build_demo_financial_statements


def data_agent(state: AnalysisState) -> AnalysisState:
    request = state["request"]
    state["statements"] = build_demo_financial_statements(request.ticker, request.years)
    return state
