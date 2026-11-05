from datetime import UTC, datetime

from app.agents.state import AnalysisState


def research_agent(state: AnalysisState) -> AnalysisState:
    request = state["request"]
    ticker = request.ticker.upper()
    accessed_at = datetime.now(UTC).isoformat()

    citations = [
        {
            "title": f"{ticker} annual report and investor relations filings",
            "url": f"https://www.sec.gov/edgar/search/#/q={ticker}",
            "publisher": "U.S. Securities and Exchange Commission",
            "accessed_at": accessed_at,
        },
        {
            "title": f"{request.company_name} investor relations",
            "url": f"https://www.google.com/search?q={ticker}+investor+relations",
            "publisher": "Company investor relations search",
            "accessed_at": accessed_at,
        },
    ]

    state["research_notes"] = [
        {
            "topic": "business_context",
            "finding": f"{request.company_name} is analyzed across {', '.join(map(str, request.years))}.",
            "citation_index": 0,
        },
        {
            "topic": "analyst_focus",
            "finding": f"Focus areas: {', '.join(request.focus_areas)}.",
            "citation_index": 1,
        },
    ]
    state["citations"] = citations
    return state
