from src.logger import logger


class MemoryManager:
    """
    Gestion de la mémoire conversationnelle.
    - Short-term : garde les k derniers échanges
    - Utilisé pour enrichir le contexte de chaque requête
    """

    def __init__(self, k: int = 5):
        self.k = k  # nombre max d'échanges conservés
        self.history = []  # liste de tuples (query, response)

    def add(self, query: str, response: str):
        """Ajoute un échange à l'historique."""
        self.history.append({"query": query, "response": response})
        if len(self.history) > self.k:
            self.history.pop(0)  # supprime le plus ancien
        logger.debug(f"[Memory] Historique mis à jour ({len(self.history)}/{self.k})")

    def format_history(self) -> str:
        """Retourne l'historique formaté pour injection dans le prompt."""
        if not self.history:
            return "Aucun historique."
        return "\n".join([
            f"Q: {item['query']}\nR: {item['response']}"
            for item in self.history
        ])

    def clear(self):
        """Réinitialise la mémoire."""
        self.history = []
        logger.info("[Memory] Historique réinitialisé")