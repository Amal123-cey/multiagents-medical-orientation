def physician_review(state):
    physician_treatment = state.get("physician_treatment")

    # Si le médecin n'a pas encore répondu,
    # on attend l'intervention humaine
    if not physician_treatment:
        return {
            "next": "WAIT_PHYSICIAN"
        }

    # Une fois l'avis fourni,
    # on passe au rapport final
    return {
        "physician_treatment": physician_treatment,
        "next": "report_agent"
    }