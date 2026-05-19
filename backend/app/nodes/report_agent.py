def report_agent(state):
    patient_case = state.get("patient_case", "")
    patient_answers = state.get("patient_answers", [])
    diagnostic_summary = state.get("diagnostic_summary", "")
    interim_care = state.get("interim_care", "")
    physician_treatment = state.get("physician_treatment", "")

    # Prendre seulement les 5 premières réponses pour éviter les doublons
    answers_to_show = patient_answers[:5] if len(patient_answers) >= 5 else patient_answers
    
    # Mapper les réponses aux questions
    questions_labels = [
        "Depuis quand avez-vous ces symptômes ?",
        "Avez-vous de la fièvre ?",
        "Ressentez-vous une douleur particulière ? Si oui, où ?",
        "Avez-vous des antécédents médicaux importants ?",
        "Avez-vous des signes graves (essoufflement, douleur thoracique, perte de conscience) ?"
    ]
    
    # Format conversationnel style ChatGPT
    qa_conversation = ""
    for i, (question, answer) in enumerate(zip(questions_labels, answers_to_show)):
        # Case Question (style système/assistant)
        qa_conversation += f"""
╔═══════════════════════════════════════════════════════════════════════════╗
║ 🏥 SYSTÈME - QUESTION {i+1}                                                    ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  {question}
║                                                                           ║
╚═══════════════════════════════════════════════════════════════════════════╝

"""
        
        # Case Réponse (style utilisateur)
        qa_conversation += f"""
┌───────────────────────────────────────────────────────────────────────────┐
│ 👤 PATIENT - RÉPONSE {i+1}                                                    │
├───────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  {answer}
│                                                                           │
└───────────────────────────────────────────────────────────────────────────┘

"""

    final_report = f"""
╔════════════════════════════════════════════════════════════════════════════╗
║                 RAPPORT FINAL D'ORIENTATION CLINIQUE                       ║
║                    Système Multi-Agents Médical                             ║
╚════════════════════════════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 1. CAS INITIAL DU PATIENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{patient_case}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❓ 2. CONVERSATION MÉDICALE - QUESTIONS ET RÉPONSES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{qa_conversation}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🔍 3. SYNTHÈSE CLINIQUE PRÉLIMINAIRE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{diagnostic_summary}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💊 4. RECOMMANDATION INTERMÉDIAIRE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{interim_care}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
👨‍⚕️ 5. AVIS DU MÉDECIN TRAITANT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

{physician_treatment}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📝 6. CONCLUSION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✓ Ce rapport constitue une ORIENTATION CLINIQUE PRÉLIMINAIRE uniquement.

⚠️ AVERTISSEMENT IMPORTANT :
   Ce système ne remplace PAS une consultation médicale complète.
   En cas de doute ou d'aggravation des symptômes, consultez immédiatement
   un professionnel de santé qualifié.

╔════════════════════════════════════════════════════════════════════════════╗
║  Rapport généré par le Système Multi-Agents Médical - Confidentialité     ║
╚════════════════════════════════════════════════════════════════════════════╝
"""

    return {
        "final_report": final_report,
        "next": "FINISH"
    }