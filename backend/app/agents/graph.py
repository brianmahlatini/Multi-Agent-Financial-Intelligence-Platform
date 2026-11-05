from langgraph.graph import END, StateGraph

from app.agents.analyst_agent import analyst_agent
from app.agents.data_agent import data_agent
from app.agents.report_agent import report_agent
from app.agents.research_agent import research_agent
from app.agents.risk_agent import risk_agent
from app.agents.state import AnalysisState
from app.schemas.analysis import AnalysisRequest


def build_analysis_graph():
    graph = StateGraph(AnalysisState)
    graph.add_node("research", research_agent)
    graph.add_node("data", data_agent)
    graph.add_node("analyst", analyst_agent)
    graph.add_node("risk", risk_agent)
    graph.add_node("report", report_agent)

    graph.set_entry_point("research")
    graph.add_edge("research", "data")
    graph.add_edge("data", "analyst")
    graph.add_edge("analyst", "risk")
    graph.add_edge("risk", "report")
    graph.add_edge("report", END)
    return graph.compile()


def run_analysis_graph(request: AnalysisRequest) -> dict:
    state: AnalysisState = {"request": request}
    result = build_analysis_graph().invoke(state)
    return {
        "executive_summary": result["executive_summary"],
        "research_notes": result["research_notes"],
        "ratios": result["ratios"],
        "trends": result["trends"],
        "risks": result["risks"],
        "citations": result["citations"],
        "report_sections": result["report_sections"],
    }
