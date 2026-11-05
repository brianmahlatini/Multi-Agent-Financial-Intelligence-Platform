from app.agents.state import AnalysisState
from app.services.financial_calculations import calculate_ratios, calculate_trends


def analyst_agent(state: AnalysisState) -> AnalysisState:
    statements = state["statements"]
    state["ratios"] = calculate_ratios(statements)
    state["trends"] = calculate_trends(statements)
    return state
