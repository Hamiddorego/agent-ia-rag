from src.vectorstore.indexer import run_indexing
from src.agents.orchestrator import Orchestrator
from src.logger import logger
from pathlib import Path
from src.config import config


def main():
    logger.info("=== Démarrage du système RAG RH ===")

    # Étape 1 — Indexation si l'index n'existe pas encore
    if not Path(config.FAISS_INDEX_PATH).exists():
        logger.info("Index FAISS absent — lancement de l'indexation...")
        run_indexing()
    else:
        logger.info("Index FAISS existant détecté — indexation ignorée")

    # Étape 2 — Lancer l'orchestrateur
    orchestrator = Orchestrator()

    # Simulation d'une conversation complète
    questions = [
        "Combien de jours de congés payés ai-je par an ?",
        "Quelles sont les étapes d'intégration pour un nouveau collaborateur ?",
        "Peut-on faire du télétravail et quelle est l'indemnité ?",
        "Combien de RTT ai-je par an ?",
    ]

    print("\n" + "="*60)
    print("       SYSTÈME RAG RH — DÉMONSTRATION")
    print("="*60)

    for question in questions:
        print(f"\n❓ {question}")
        result = orchestrator.chat(question)
        print(f"🤖 Agent    : {result['agent']}")
        print(f"📄 Chunks   : {result.get('chunks_count', 0)}")
        print(f"💬 Réponse  : {result['response'][:400]}...")
        print("-"*60)

    logger.info("=== Démonstration terminée ===")


if __name__ == "__main__":
    main()