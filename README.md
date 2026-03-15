---
title: Agent IA RAG RH
emoji: 🤖
colorFrom: blue
colorTo: indigo
sdk: docker
app_file: app.py
pinned: false
---

# Agent IA RAG — Recherche Documentaire RH

Système multi-agents de recherche documentaire RH basé sur RAG (Retrieval-Augmented Generation),
construit avec LangChain, FAISS et fastembed.

## Architecture
```
Requête utilisateur
       │
       ▼
  [Router Agent]  ──── détection par mots-clés
       │
  ┌────┴─────┐──────────────┐
  ▼          ▼              ▼
PolicyAgent  OnboardingAgent  SearchAgent
  │          │              │
  └──────────┴──────────────┘
             │
      [FAISS Vector Store]
             │
      [fastembed Embeddings]
             │
      [Documents RH indexés]
```

## Stack technique

- **LangChain** — orchestration des agents et prompts
- **FAISS** — vector store pour la recherche sémantique
- **fastembed** — embeddings locaux, sans dépendance API
- **loguru** — logs structurés
- **pytest** — tests unitaires

## Installation
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Lancement
```bash
# Indexation + démonstration complète
python -m src.main

# Tests
python -m pytest tests/ -v
```

## Structure
```
src/
├── ingestion/     # Loaders, chunking, pipeline
├── embeddings/    # Modèle fastembed
├── vectorstore/   # Index FAISS, recherche
├── agents/        # Router, agents spécialisés, orchestrateur
├── memory/        # Gestion mémoire conversationnelle
└── prompts/       # Templates de prompts
```

## Agents disponibles

| Agent | Rôle | Catégorie RH |
|---|---|---|
| PolicyAgent | Congés, RTT, règles RH | conges_absences |
| OnboardingAgent | Intégration, nouveaux arrivants | onboarding |
| SearchAgent | Recherche générale | tous documents |

## Métriques

- Latence moyenne : < 2s par requête
- Couverture tests : 16 tests unitaires
- Documents indexés : extensible (PDF, TXT, DOCX)