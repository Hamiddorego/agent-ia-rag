from src.agents.router import run_agent
from src.memory.memory_manager import MemoryManager
from src.logger import logger


class Orchestrator:
    """
    Point d'entrée principal du système multi-agents.
    Gère le routing, la mémoire et l'historique des échanges.
    """

    def __init__(self):
        self.memory = MemoryManager(k=5)
        logger.info("[Orchestrator] Initialisé")

    def chat(self, query: str) -> dict:
        """
        Traite une requête utilisateur de bout en bout.
        """
        # Récupère l'historique
        chat_history = self.memory.format_history()

        # Route + exécute l'agent
        result = run_agent(query, chat_history)

        # Sauvegarde en mémoire
        self.memory.add(query, result["response"][:200])  # résumé tronqué

        logger.info(f"[Orchestrator] Réponse générée par {result['agent']}")
        return result


if __name__ == "__main__":
    orchestrator = Orchestrator()

    # Simulation d'une conversation
    questions = [
        "Combien de jours de congés payés ai-je par an ?",
        "Quelles sont les étapes d'intégration pour un nouveau collaborateur ?",
        "Peut-on faire du télétravail ?",
    ]

    for question in questions:
        print(f"\n{'='*50}")
        print(f"Question : {question}")
        result = orchestrator.chat(question)
        print(f"Agent    : {result['agent']}")
        print(f"Réponse  : {result['response'][:300]}...")