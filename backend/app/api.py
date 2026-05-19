from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4

from app.graph import graph

app = FastAPI(title="Medical Multi-Agent System")

sessions = {}


class StartConsultationRequest(BaseModel):
    patient_case: str


class AnswerRequest(BaseModel):
    thread_id: str
    answer: str


class PhysicianReviewRequest(BaseModel):
    thread_id: str
    physician_treatment: str


@app.post("/sessions/start")
def start_session():
    thread_id = str(uuid4())

    sessions[thread_id] = {
        "patient_case": "",
        "question_count": 0,
        "patient_answers": [],
        "current_question": "",
        "diagnostic_summary": "",
        "interim_care": "",
        "physician_treatment": "",
        "final_report": ""
    }

    return {"thread_id": thread_id}


@app.post("/consultation/start")
def start_consultation(request: StartConsultationRequest):
    thread_id = str(uuid4())

    initial_state = {
        "patient_case": request.patient_case,
        "question_count": 0,
        "patient_answers": []
    }

    result = graph.invoke(initial_state)
    sessions[thread_id] = result

    return {
        "thread_id": thread_id,
        "current_question": result.get("current_question"),
        "state": result
    }


@app.post("/consultation/resume")
def resume_consultation(request: AnswerRequest):
    state = sessions.get(request.thread_id)

    if not state:
        return {"error": "Session introuvable"}

    patient_answers = state.get("patient_answers", [])
    patient_answers.append(request.answer)

    state["patient_answers"] = patient_answers
    state["question_count"] = state.get("question_count", 0) + 1

    result = graph.invoke(state)
    sessions[request.thread_id] = result

    return {
        "thread_id": request.thread_id,
        "current_question": result.get("current_question"),
        "diagnostic_summary": result.get("diagnostic_summary"),
        "interim_care": result.get("interim_care"),
        "state": result
    }


@app.post("/consultation/physician-review")
def add_physician_review(request: PhysicianReviewRequest):
    state = sessions.get(request.thread_id)

    if not state:
        return {"error": "Session introuvable"}

    # Ajouter l'avis du médecin dans le state
    state["physician_treatment"] = request.physician_treatment

    # Forcer le passage vers le Report Agent
    state["next"] = "report_agent"

    result = graph.invoke(state)
    sessions[request.thread_id] = result

    return {
        "thread_id": request.thread_id,
        "final_report": result.get("final_report"),
        "state": result
    }


@app.get("/consultation/{thread_id}")
def get_consultation(thread_id: str):
    state = sessions.get(thread_id)

    if not state:
        return {"error": "Session introuvable"}

    return state


@app.get("/consultation/{thread_id}/report")
def get_report(thread_id: str):
    state = sessions.get(thread_id)

    if not state:
        return {"error": "Session introuvable"}

    return {
        "final_report": state.get("final_report")
    }