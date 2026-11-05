from app.agents.state import AnalysisState


def report_agent(state: AnalysisState) -> AnalysisState:
    request = state["request"]
    latest_year = max(state["ratios"].keys())
    latest = state["ratios"][latest_year]
    top_risk = state["risks"][0]

    summary = (
        f"{request.company_name} ({request.ticker.upper()}) shows a {state['trends']['revenue_cagr']:.1%} "
        f"revenue CAGR across the requested period, with a latest net margin of {latest['net_margin']:.1%}. "
        f"The primary risk signal is {top_risk['category']}: {top_risk['signal']}. "
        "This draft requires human approval before distribution."
    )

    state["executive_summary"] = summary
    state["report_sections"] = {
        "investment_snapshot": summary,
        "ratio_analysis": state["ratios"],
        "trend_analysis": state["trends"],
        "risk_review": state["risks"],
        "citations": state["citations"],
        "approval_required": True,
    }
    return state
