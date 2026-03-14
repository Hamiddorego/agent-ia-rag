from src.ingestion.pipeline import run_ingestion
from src.vectorstore.store import build_vectorstore
from src.logger import logger


def run_indexing(data_dir: str = "data/raw"):
    """
    Pipeline complet : ingestion → embeddings → index FAISS.
    """
    logger.info("=== Démarrage pipeline d'indexation ===")

    # Étape 1 — Ingestion
    chunks = run_ingestion(data_dir)
    if not chunks:
        logger.error("Aucun chunk à indexer.")
        return None

    # Étape 2 — Indexation FAISS
    vectorstore = build_vectorstore(chunks)

    logger.info("=== Pipeline d'indexation terminé ===")
    return vectorstore


if __name__ == "__main__":
    vectorstore = run_indexing()

    if vectorstore:
        # Test rapide de recherche
        from src.vectorstore.store import search

        print("\n--- Test de recherche ---")
        query = "combien de jours de congés payés ?"
        results = search(query, k=2)

        for i, doc in enumerate(results):
            print(f"\nRésultat {i+1} :")
            print(f"  Catégorie : {doc.metadata.get('categorie')}")
            print(f"  Source    : {doc.metadata.get('source')}")
            print(f"  Contenu   : {doc.page_content[:150]}")