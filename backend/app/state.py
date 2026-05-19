from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class MedicalState(TypedDict, total=False):
    messages: Annotated[list, add_messages]

    next: Literal[
    "diagnostic_agent",
    "physician_review",
    "report_agent",
    "WAIT_PATIENT",
    "WAIT_PHYSICIAN",
    "FINISH"
]

    patient_case: str
    question_count: int
    current_question: str
    patient_answers: list

    diagnostic_summary: str
    interim_care: str
    physician_treatment: str
    final_report: str