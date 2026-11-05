from app.agents.state import AnalysisState


def risk_agent(state: AnalysisState) -> AnalysisState:
    latest_year = max(state["ratios"].keys())
    latest = state["ratios"][latest_year]
    risks: list[dict] = []

    if latest["current_ratio"] < 1.2:
        risks.append(
            {
                "severity": "high",
                "category": "liquidity",
                "signal": "Current ratio below 1.2",
                "recommendation": "Review working-capital resilience and near-term obligations.",
            }
        )

    if latest["debt_to_equity"] > 2.0:
        risks.append(
            {
                "severity": "medium",
                "category": "leverage",
                "signal": "Debt-to-equity above 2.0",
                "recommendation": "Assess refinancing exposure and covenant headroom.",
            }
        )

    if state["trends"]["revenue_cagr"] < 0:
        risks.append(
            {
                "severity": "medium",
                "category": "growth",
                "signal": "Negative revenue CAGR",
                "recommendation": "Investigate demand pressure, pricing changes, or segment mix shifts.",
            }
        )

    if latest["free_cash_flow_margin"] < 0:
        risks.append(
            {
                "severity": "medium",
                "category": "cash_flow",
                "signal": "Negative free cash flow margin",
                "recommendation": "Separate temporary investment cycles from structural cash burn.",
            }
        )

    state["risks"] = risks or [
        {
            "severity": "low",
            "category": "overall",
            "signal": "No threshold breach in demo analytics",
            "recommendation": "Validate against source filings before investment decisions.",
        }
    ]
    return state
