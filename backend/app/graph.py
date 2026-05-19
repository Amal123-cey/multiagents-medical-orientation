from langgraph.graph import StateGraph, START, END

from app.state import MedicalState
from app.nodes.supervisor import supervisor
from app.nodes.diagnostic_agent import diagnostic_agent
from app.nodes.physician_review import physician_review
from app.nodes.report_agent import report_agent


def route_next(state):
    next_step = state.get("next")

    if next_step == "diagnostic_agent":
        return "diagnostic_agent"

    if next_step == "physician_review":
        return "physician_review"

    if next_step == "report_agent":
        return "report_agent"

    if next_step == "WAIT_PATIENT":
        return "WAIT_PATIENT"

    if next_step == "WAIT_PHYSICIAN":
        return "WAIT_PHYSICIAN"

    if next_step == "FINISH":
        return "FINISH"

    return "FINISH"


workflow = StateGraph(MedicalState)

workflow.add_node("supervisor", supervisor)
workflow.add_node("diagnostic_agent", diagnostic_agent)
workflow.add_node("physician_review", physician_review)
workflow.add_node("report_agent", report_agent)

workflow.add_edge(START, "supervisor")

workflow.add_conditional_edges(
    "supervisor",
    route_next,
    {
        "diagnostic_agent": "diagnostic_agent",
        "physician_review": "physician_review",
        "report_agent": "report_agent",
        "WAIT_PATIENT": END,
        "WAIT_PHYSICIAN": END,
        "FINISH": END
    }
)

workflow.add_conditional_edges(
    "diagnostic_agent",
    route_next,
    {
        "WAIT_PATIENT": END,
        "physician_review": "physician_review",
        "WAIT_PHYSICIAN": END,
        "FINISH": END
    }
)

workflow.add_conditional_edges(
    "physician_review",
    route_next,
    {
        "WAIT_PHYSICIAN": END,
        "report_agent": "report_agent",
        "FINISH": END
    }
)

workflow.add_edge("report_agent", END)

graph = workflow.compile()