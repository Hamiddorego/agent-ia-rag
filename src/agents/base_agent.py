from langchain_core.documents import Document
from src.vectorstore.store import search
from src.prompts.templates import AGENT_PROMPT
from src.logger import logger


class BaseAgent:
    """
    Agent de base — tous les agents spécialisés héritent de cette classe.
    """
    def __init__(self, name: str, role: str, category: str = None):
        self.name = name
        self.role = role
        self.category = category  # filtre FAISS par catégorie RH

    def retrieve(self, query: str, k: int = 3) -> list[Document]:
        """Récupère les chunks pertinents depuis FAISS."""
        return search(query, k=k, filter_category=self.category)

    def format_context(self, docs: list[Document]) -> str:
        """Formate les documents récupérés en contexte lisible."""
        return "\n\n".join([
            f"[{doc.metadata.get('source', 'inconnu')}]\n{doc.page_content}"
            for doc in docs
        ])

    def run(self, query: str, chat_history: str = "") -> str:
        """
        Exécute l'agent : retrieve → format → génère la réponse.
        """
        logger.info(f"[{self.name}] Traitement de la requête : '{query}'")

        # Retrieval
        docs = self.retrieve(query)
        if not docs:
            return "Je n'ai pas trouvé d'information pertinente dans les documents RH."

        # Formatage du contexte
        context = self.format_context(docs)

        # Construction du prompt final
        prompt = AGENT_PROMPT.format(
            role=self.role,
            context=context,
            chat_history=chat_history or "Aucun historique.",
            question=query
        )

        logger.info(f"[{self.name}] Prompt construit ({len(prompt)} caractères)")

        # Pour l'instant on retourne le prompt — le LLM sera branché en Phase 4.4
        return prompt