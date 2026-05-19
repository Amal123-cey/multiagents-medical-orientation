import streamlit as st
import requests
from io import BytesIO
from datetime import datetime

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
    from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Système Multi-Agents Médical", layout="centered")

st.title("🩺 Système Multi-Agents Médical")
st.write("Orientation clinique préliminaire avec validation médecin.")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

if "current_question" not in st.session_state:
    st.session_state.current_question = None

if "question_history" not in st.session_state:
    st.session_state.question_history = []

if "answer_input" not in st.session_state:
    st.session_state.answer_input = ""

if "answer_error" not in st.session_state:
    st.session_state.answer_error = False

if "status_message" not in st.session_state:
    st.session_state.status_message = ""

if "diagnostic_summary" not in st.session_state:
    st.session_state.diagnostic_summary = None

if "interim_care" not in st.session_state:
    st.session_state.interim_care = None

if "final_report" not in st.session_state:
    st.session_state.final_report = None


def submit_answer():
    answer = st.session_state.answer_input
    if not answer.strip():
        st.session_state.answer_error = True
        st.session_state.status_message = ""
        return

    st.session_state.answer_error = False
    st.session_state.question_history.append({
        "question": st.session_state.current_question,
        "answer": answer
    })
    st.session_state.answer_input = ""

    response = requests.post(
        f"{API_URL}/consultation/resume",
        json={
            "thread_id": st.session_state.thread_id,
            "answer": answer
        }
    )
    data = response.json()

    st.session_state.current_question = data.get("current_question")
    st.session_state.diagnostic_summary = data.get("diagnostic_summary")
    st.session_state.interim_care = data.get("interim_care")

    if st.session_state.diagnostic_summary:
        st.session_state.status_message = "done"
    else:
        st.session_state.status_message = "continue"


st.header("1. Cas initial du patient")

patient_case = st.text_area(
    "Décrivez le cas du patient",
    placeholder="Exemple : Patient de 25 ans avec toux, fatigue et fièvre légère depuis deux jours."
)

if st.button("Démarrer la consultation"):
    response = requests.post(
        f"{API_URL}/consultation/start",
        json={"patient_case": patient_case}
    )

    data = response.json()
    st.session_state.thread_id = data["thread_id"]
    st.session_state.current_question = data["current_question"]
    st.session_state.question_history = []
    st.session_state.answer_input = ""
    st.session_state.diagnostic_summary = None
    st.session_state.interim_care = None
    st.session_state.final_report = None

    st.success("Consultation démarrée.")

if st.session_state.current_question:
    st.header("2. Questions patient")

    # Affichage conversationnel des questions et réponses précédentes
    for item in st.session_state.question_history:
        st.markdown(
            f"""
            <div style='border:1px solid #e6e6e6; border-radius:14px; padding:12px; margin-bottom:12px; background:#f8fafc;'>
              <div style='font-weight:700; color:#0f4c81; margin-bottom:8px;'>Question</div>
              <div style='padding:10px; border-radius:10px; background:#ffffff; border:1px solid #d9e2ec;'>{item['question']}</div>
              <div style='font-weight:700; color:#2c6a12; margin-top:12px; margin-bottom:8px;'>Réponse</div>
              <div style='padding:10px; border-radius:10px; background:#ffffff; border:1px solid #d9e2ec;'>{item['answer']}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        "<div style='border:2px solid #0f4c81; border-radius:16px; padding:16px; margin-bottom:16px; background:#eef7ff;'>"
        f"<div style='font-weight:700; color:#0f4c81; margin-bottom:10px;'>Question suivante</div>"
        f"<div style='padding:12px; border-radius:12px; background:#ffffff; border:1px solid #d9e2ec;'>{st.session_state.current_question}</div>"
        "</div>",
        unsafe_allow_html=True
    )

    answer = st.text_input("Réponse du patient", key="answer_input")
    st.button("Envoyer la réponse", key="send_answer", on_click=submit_answer)

    if st.session_state.answer_error:
        st.error("Veuillez entrer une réponse avant de continuer.")
    elif st.session_state.status_message == "continue":
        st.success("✅ Réponse enregistrée. Passez à la question suivante.")
    elif st.session_state.status_message == "done":
        st.success("✅ Les 5 questions sont terminées!")

if st.session_state.diagnostic_summary:
    st.header("3. Synthèse clinique préliminaire")

    st.write(st.session_state.diagnostic_summary)

    st.header("4. Recommandation intermédiaire")

    st.write(st.session_state.interim_care)

    st.header("5. Revue médecin")

    physician_treatment = st.text_area(
        "Avis du médecin / conduite à tenir",
        placeholder="Repos, hydratation, paracétamol si fièvre, consultation si aggravation."
    )

    if st.button("Valider l'avis médecin"):
        response = requests.post(
            f"{API_URL}/consultation/physician-review",
            json={
                "thread_id": st.session_state.thread_id,
                "physician_treatment": physician_treatment
            }
        )

        data = response.json()

        final_report = data.get("final_report")

        if not final_report:
            final_report = data.get("state", {}).get("final_report")

        st.session_state.final_report = final_report

        if st.session_state.final_report:
            st.success("Rapport final généré.")
        else:
            st.error("Le rapport final n'a pas été trouvé dans la réponse backend.")

if st.session_state.final_report:
    st.header("6. 📄 Rapport final")
    
    # ===== FONCTION POUR GÉNÉRER LE PDF =====
    def generate_pdf_report(report_text):
        """Génère un PDF du rapport"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, topMargin=0.5*inch, bottomMargin=0.5*inch)
        
        styles = getSampleStyleSheet()
        
        # Styles personnalisés
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor='#1f4788',
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=12,
            textColor='#2e5c8a',
            spaceAfter=8,
            spaceBefore=8,
            fontName='Helvetica-Bold'
        )
        
        body_style = ParagraphStyle(
            'CustomBody',
            parent=styles['BodyText'],
            fontSize=10,
            alignment=TA_JUSTIFY,
            spaceAfter=6,
            fontName='Helvetica'
        )
        
        # Contenu du PDF
        story = []
        
        # En-tête
        story.append(Paragraph("🩺 RAPPORT FINAL D'ORIENTATION CLINIQUE", title_style))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph(f"<i>Généré le : {datetime.now().strftime('%d/%m/%Y à %H:%M')}</i>", body_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Contenu du rapport (parse le texte)
        lines = report_text.split('\n')
        for line in lines:
            line = line.strip()
            if not line:
                story.append(Spacer(1, 0.1*inch))
            elif line.startswith('╔') or line.startswith('╚') or line.startswith('━'):
                # Ignorer les lignes de décoration
                continue
            elif any(emoji in line for emoji in ['📋', '⏱️', '🌡️', '🤕', '📝', '✅', '🚨', '❓', '💪', '⚠️']):
                # Sections principales
                story.append(Paragraph(line, heading_style))
            elif line.startswith('Q'):
                # Questions
                story.append(Paragraph(f"<b>{line}</b>", body_style))
            else:
                story.append(Paragraph(line, body_style))
        
        # Signature
        story.append(Spacer(1, 0.4*inch))
        story.append(Paragraph("_" * 50, body_style))
        story.append(Paragraph("<i>⚠️ Ce rapport constitue une orientation clinique préliminaire uniquement.<br/>Il ne remplace pas une consultation médicale complète.</i>", body_style))
        
        # Générer le PDF
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    
    # ===== BOUTONS DE TÉLÉCHARGEMENT =====
    st.subheader("📥 Télécharger le rapport")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if REPORTLAB_AVAILABLE:
            pdf_data = generate_pdf_report(st.session_state.final_report)
            st.download_button(
                label="📄 Télécharger (PDF)",
                data=pdf_data,
                file_name=f"rapport_orientation_clinique_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf",
                mime="application/pdf"
            )
        else:
            st.info("Le module reportlab n'est pas installé. Le téléchargement PDF est désactivé.")
    
    with col2:
        # TXT
        st.download_button(
            label="📝 Télécharger (TXT)",
            data=st.session_state.final_report,
            file_name=f"rapport_orientation_clinique_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain"
        )