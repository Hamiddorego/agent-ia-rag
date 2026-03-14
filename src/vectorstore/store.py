from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from src.embeddings.embedder import get_embeddings
from src.config import config
from src.logger import logger


def build_vectorstore(chunks: list[Document]) -> FAISS:
    """
    Crée un index FAISS à partir des chunks et le sauvegarde sur disque.
    """
    logger.info(f"Construction de l'index FAISS ({len(chunks)} chunks)...")

    embeddings = get_embeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)

    # Sauvegarde sur disque
    Path(config.FAISS_INDEX_PATH).mkdir(parents=True, exist_ok=True)
    vectorstore.save_local(config.FAISS_INDEX_PATH)

    logger.info(f"Index FAISS sauvegardé : {config.FAISS_INDEX_PATH}")
    return vectorstore


def load_vectorstore() -> FAISS:
    """
    Charge un index FAISS existant depuis le disque.
    """
    index_path = config.FAISS_INDEX_PATH

    if not Path(index_path).exists():
        raise FileNotFoundError(
            f"Index FAISS introuvable : {index_path}. "
            "Lance d'abord build_vectorstore()."
        )

    embeddings = get_embeddings()
    vectorstore = FAISS.load_local(
        index_path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    logger.info(f"Index FAISS chargé depuis : {index_path}")
    return vectorstore


def search(query: str, k: int = 4, filter_category: str = None) -> list[Document]:
    """
    Recherche les k chunks les plus proches sémantiquement.
    Filtre optionnel par catégorie RH.
    """
    vectorstore = load_vectorstore()

    if filter_category:
        results = vectorstore.similarity_search(
            query, k=k,
            filter={"categorie": filter_category}
        )
    else:
        results = vectorstore.similarity_search(query, k=k)

    logger.info(f"Requête : '{query}' → {len(results)} résultat(s)")
    return results