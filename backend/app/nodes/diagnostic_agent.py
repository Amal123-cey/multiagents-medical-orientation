from app.tools.patient_tools import ask_patient
from app.tools.care_tools import recommend_interim_care
from app.tools.synthesis_tools import generate_personalized_summary


def diagnostic_agent(state):
    question_count = state.get("question_count", 0)
    patient_answers = state.get("patient_answers", [])
    patient_case = state.get("patient_case", "")

    # Les 5 questions ont toutes des réponses
    if len(patient_answers) >= 5:
        # Après 5 réponses, on génère la synthèse personnalisée et la recommandation.
        diagnostic_summary = generate_personalized_summary(patient_case, patient_answers)
        interim_care = recommend_interim_care(patient_answers)

        return {
            "diagnostic_summary": diagnostic_summary,
            "interim_care": interim_care,
            "question_count": 5,
            "patient_answers": patient_answers,
            "next": "physician_review"
        }

    # Sinon, on prépare la prochaine question et on attend la réponse
    question = ask_patient(len(patient_answers))

    return {
        "current_question": question,
        "question_count": len(patient_answers),
        "patient_answers": patient_answers,
        "next": "WAIT_PATIENT"
    }
