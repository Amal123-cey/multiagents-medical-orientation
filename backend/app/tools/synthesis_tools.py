"""
Outils pour générer une synthèse clinique personnalisée
"""

QUESTIONS = [
    "Depuis quand avez-vous ces symptômes ?",
    "Avez-vous de la fièvre ?",
    "Ressentez-vous une douleur particulière ? Si oui, où ?",
    "Avez-vous des antécédents médicaux importants ?",
    "Avez-vous des signes graves comme essoufflement, douleur thoracique ou perte de conscience ?"
]


def generate_personalized_summary(patient_case: str, patient_answers: list) -> str:
    """
    Génère une synthèse clinique personnalisée avec chaque question et sa réponse.
    
    Args:
        patient_case: Description initiale du cas du patient
        patient_answers: Liste des réponses du patient (min 5)
    
    Returns:
        Synthèse clinique personnalisée avec questions-réponses structurées
    """
    
    # Prendre seulement les 5 premières réponses
    answers = patient_answers[:5] if len(patient_answers) >= 5 else patient_answers
    
    if len(answers) < 5:
        return "Données insuffisantes pour générer une synthèse complète."
    
    # Construire la synthèse
    summary_parts = []
    
    # En-tête
    summary_parts.append(f"📋 Contexte clinique : {patient_case}\n")
    
    # Afficher chaque question avec sa réponse
    summary_parts.append("═══ QUESTIONS ET RÉPONSES ═══\n")
    
    for i, (question, answer) in enumerate(zip(QUESTIONS, answers)):
        summary_parts.append(f"Q{i+1}. {question}")
        summary_parts.append(f"   → Réponse : {answer}\n")
    
    # Analyse personnalisée
    summary_parts.append("═══ ANALYSE CLINIQUE ═══\n")
    
    # Mapper les réponses
    symptom_duration = answers[0]
    fever_status = answers[1]
    pain_info = answers[2]
    medical_history = answers[3]
    red_flags = answers[4]
    
    # Normaliser
    fever_lower = fever_status.lower()
    pain_lower = pain_info.lower()
    history_lower = medical_history.lower()
    flags_lower = red_flags.lower()
    
    # Analyse fièvre
    if any(word in fever_lower for word in ["oui", "yes", "37.", "38.", "39.", "40."]):
        summary_parts.append("🌡️ Fièvre : Présente - signe inflammatoire important")
    elif any(word in fever_lower for word in ["non", "no", "pas", "aucune", "néant"]):
        summary_parts.append("🌡️ Fièvre : Absente")
    else:
        summary_parts.append(f"🌡️ Fièvre : {fever_status}")
    
    # Analyse douleur
    if any(word in pain_lower for word in ["non", "no", "pas", "aucune", "rien", "néant"]):
        summary_parts.append("💪 Douleur : Aucune rapportée")
    elif any(word in pain_lower for word in ["poitrine", "thorax", "cœur", "chest", "thoracic"]):
        summary_parts.append("🚨 Douleur thoracique : Investigation urgente requise")
    elif any(word in pain_lower for word in ["tête", "head", "migraine", "céphal", "gorge", "throat"]):
        summary_parts.append("🤕 Céphalée/Mal de gorge : À évaluer dans le contexte clinique")
    elif any(word in pain_lower for word in ["abdomen", "ventre", "belly", "stomach", "gastrique"]):
        summary_parts.append("🤕 Douleur abdominale : À investiguer")
    else:
        summary_parts.append(f"🤕 Douleur : {pain_info}")
    
    # Analyse antécédents
    if any(word in history_lower for word in ["non", "no", "aucun", "pas", "néant", "rien"]):
        summary_parts.append("📝 Antécédents : Aucun rapporté")
    elif any(word in history_lower for word in ["diabète", "diabetes", "hypertension", "hta", "asthme", "asthma", "cardiaque", "cardiac"]):
        summary_parts.append(f"⚠️ Antécédents significatifs : {medical_history}")
    else:
        summary_parts.append(f"📝 Antécédents : {medical_history}")
    
    # Analyse signes graves
    if any(word in flags_lower for word in ["oui", "yes"]):
        red_flag_details = []
        if any(word in flags_lower for word in ["essoufflement", "dyspnée", "breathlessness", "shortness", "souffle"]):
            red_flag_details.append("essoufflement")
        if any(word in flags_lower for word in ["poitrine", "thorax", "chest", "cardiaque"]):
            red_flag_details.append("douleur thoracique")
        if any(word in flags_lower for word in ["conscience", "syncope", "consciousness", "fainting", "perte", "malaise"]):
            red_flag_details.append("altération de la conscience")
        
        if red_flag_details:
            summary_parts.append(f"🚨 SIGNES D'ALERTE : {', '.join(red_flag_details)}")
        else:
            summary_parts.append("🚨 Signes graves rapportés")
    elif any(word in flags_lower for word in ["non", "no", "pas", "aucun", "rien", "néant"]):
        summary_parts.append("✅ Signes graves : Aucun rapporté")
    else:
        summary_parts.append(f"❓ Signes graves : {red_flags}")
    
    return "\n".join(summary_parts)



