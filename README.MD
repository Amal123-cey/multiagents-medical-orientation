# Système Multi-Agents Médical avec LangGraph

GitHub : [Ajouter le lien GitHub ici]

## Description

Ce projet est une application de simulation d’orientation clinique préliminaire. Il combine un moteur de workflow multi-agents avec une interface Web Streamlit pour guider l’utilisateur à travers :

- la collecte des symptômes du patient,
- une phase de questions médicales automatisées,
- une synthèse clinique générée à partir des réponses,
- une recommandation intermédiaire,
- une validation médicale manuelle,
- la production d’un rapport final d’orientation clinique.

> Ce système est un outil pédagogique et ne remplace pas une consultation médicale réelle.

## Objectif

Fournir un prototype de pipeline médical collaboratif où :

- le `Diagnostic Agent` collecte les informations patient,
- le `Supervisor Agent` gère la navigation entre les étapes,
- le `Physician Review` permet l’intervention du médecin,
- le `Report Agent` génère un rapport final structuré.

## Structure du projet

- `backend/`
  - `app/api.py` : API FastAPI exposant les routes de consultation.
  - `app/graph.py` : définition du graphe d’état LangGraph.
  - `app/nodes/` : agents métiers (`diagnostic_agent`, `supervisor`, `physician_review`, `report_agent`).
  - `app/tools/` : fonctions utilitaires pour poser des questions, générer la synthèse et recommander une prise en charge intermédiaire.
- `frontend/`
  - `app.py` : interface Streamlit pour piloter la consultation.
- `mcp_server/`
  - `server.py` : liste des signaux d’alerte (red flags) utilisés par le système.
- `venv/` : environnement virtuel Python (non versionné).

## Architecture

Le système est composé de trois couches principales :

1. Frontend
   - `frontend/app.py` : interface utilisateur Streamlit.
   - Gère la saisie du cas patient, l’affichage des questions, la soumission des réponses et le téléchargement du rapport final.

2. Backend
   - `backend/app/api.py` : points d’entrée REST pour démarrer et poursuivre la consultation.
   - `backend/app/graph.py` : logique d’état et de transitions du workflow LangGraph.
   - `backend/app/nodes/` : agents métiers qui réalisent chaque étape du traitement.
   - `backend/app/tools/` : fonctions utilitaires pour enrichir le texte, construire la synthèse et générer les recommandations.

3. MCP / Sécurité clinique
   - `mcp_server/server.py` : moteur de détection des signaux d’alerte.
   - Permet de conserver une architecture modulable pour ajouter des règles cliniques ou une validation supplémentaire.

## Technologies utilisées

- Python 3
- FastAPI
- Uvicorn
- Streamlit
- LangGraph
- LangChain
- Pydantic
- Requests

## Installation

1. Créez et activez l’environnement virtuel :

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. Installez les dépendances :

```powershell
pip install -r backend/requirements.txt
```

## Démarrage

### Lancement de l’API backend

```powershell
cd c:\Users\amald\Desktop\multiagents-medical
uvicorn backend.app.api:app --reload --host 127.0.0.1 --port 8000
```

### Lancement du frontend Streamlit

Ouvrez un second terminal et exécutez :

```powershell
cd c:\Users\amald\Desktop\multiagents-medical\frontend
streamlit run app.py
```

## Utilisation

1. Dans l’interface Streamlit, décrivez le cas clinique du patient.
2. Cliquez sur **Démarrer la consultation**.
3. Répondez aux questions médicales affichées.
4. L’application génère une synthèse clinique préliminaire et une recommandation intermédiaire.
5. Saisissez l’avis du médecin et validez.
6. Le rapport final s’affiche et peut être téléchargé.

## Agents et workflow

- `Supervisor Agent` : décide de l’étape suivante selon l’état courant.
- `Diagnostic Agent` : pose jusqu’à 5 questions et crée la synthèse finale.
- `Physician Review` : attend l’avis médical avant de poursuivre.
- `Report Agent` : assemble le rapport final avec le cas initial, les réponses, la synthèse, la recommandation et l’avis du médecin.

## Limitations

- Le projet ne fournit pas de diagnostic définitif.
- Toute orientation clinique doit être validée par un professionnel de santé.
- La logique de traitement est actuellement basée sur des règles simples et des modèles de synthèse basiques.

