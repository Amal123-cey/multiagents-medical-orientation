def supervisor(state):
    if state.get("final_report"):
        return {"next": "FINISH"}

    # Tant que la synthèse clinique n'existe pas,
    # on retourne toujours vers Diagnostic Agent
    if not state.get("diagnostic_summary"):
        return {"next": "diagnostic_agent"}

    # Après la synthèse, on attend l'avis du médecin
    if not state.get("physician_treatment"):
        return {"next": "physician_review"}

    # Après l'avis du médecin, on génère le rapport final
    return {"next": "report_agent"}