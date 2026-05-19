from app.tools.mcp_client import get_red_flags_from_mcp


def recommend_interim_care(patient_answers: list) -> str:
    text = " ".join(patient_answers).lower()

    negative_patterns = [
        "pas d'essoufflement",
        "pas de douleur thoracique",
        "non, je n'ai pas d'essoufflement",
        "non, je n'ai pas de douleur thoracique"
    ]

    for pattern in negative_patterns:
        if pattern in text:
            return (
                "Recommandation intermédiaire : repos, hydratation et surveillance des symptômes. "
                "Consulter un médecin en cas d'aggravation. "
                "Ce système ne remplace pas une consultation médicale."
            )

    red_flags = get_red_flags_from_mcp()

    for flag in red_flags:
        if flag in text:
            return (
                "Recommandation intermédiaire : présence possible de signes d'alerte. "
                "Une consultation médicale rapide est recommandée. "
                "Ce système ne remplace pas une consultation médicale."
            )

    return (
        "Recommandation intermédiaire : repos, hydratation, surveillance des symptômes. "
        "Consulter rapidement un médecin en cas d'aggravation. "
        "Ce système ne remplace pas une consultation médicale."
    )