QUESTIONS = [
    "Depuis quand avez-vous ces symptômes ?",
    "Avez-vous de la fièvre ?",
    "Ressentez-vous une douleur particulière ? Si oui, où ?",
    "Avez-vous des antécédents médicaux importants ?",
    "Avez-vous des signes graves comme essoufflement, douleur thoracique ou perte de conscience ?"
]


def ask_patient(question_count: int) -> str:
    if question_count < len(QUESTIONS):
        return QUESTIONS[question_count]

    return "Toutes les questions ont été posées."