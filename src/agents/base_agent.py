from langchain_core.documents import Document
from src.vectorstore.store import search
from src.prompts.templates import AGENT_PROMPT
from src.logger import logger


class BaseAgent:
    def __init__(self, name: str, role: str, category: str = None):
        self.name = name
        self.role = role
        self.category = category

    def retrieve(self, query: str, k: int = 3) -> list[Document]:
        return search(query, k=k, filter_category=self.category)

    def format_context(self, docs: list[Document]) -> str:
        return "\n\n".join([
            f"[{doc.metadata.get('source', 'inconnu')}]\n{doc.page_content}"
            for doc in docs
        ])

    def run(self, query: str, chat_history: str = "") -> dict:
        logger.info(f"[{self.name}] Traitement : '{query}'")

        docs = self.retrieve(query)
        if not docs:
            return {
                "agent": self.name,
                "query": query,
                "response": "Je n'ai pas trouvé d'information pertinente.",
                "chunks_count": 0
            }

        context = self.format_context(docs)
        prompt = AGENT_PROMPT.format(
            role=self.role,
            context=context,
            chat_history=chat_history or "Aucun historique.",
            question=query
        )

        return {
            "agent": self.name,
            "query": query,
            "response": prompt,
            "chunks_count": len(docs)
        }