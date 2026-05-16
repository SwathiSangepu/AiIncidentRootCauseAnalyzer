from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents import (
    log_agent,
    root_cause_agent,
    summary_agent,
    metric_agent
)

def decide_next(state):

    if "Redis" in state["root_cause"]:
        return "summary_agent"

    return "summary_agent"

class IncidentState(TypedDict):

    logs: list

    log_analysis: list

    root_cause: str

    rag_context: str

    summary: str

    metrics: dict


workflow = StateGraph(IncidentState)

workflow.add_node("log_agent", log_agent)
workflow.add_node("root_cause_agent", root_cause_agent)
workflow.add_node("summary_agent", summary_agent)
workflow.add_node("metric_agent", metric_agent)
workflow.set_entry_point("log_agent")
workflow.add_edge("log_agent", "metric_agent")
workflow.add_edge("metric_agent", "root_cause_agent")
workflow.add_conditional_edges(
    "root_cause_agent",
    decide_next
)

workflow.add_edge("summary_agent", END)
graph = workflow.compile()