from src.ingestion.loader import load_documents
from src.ingestion.splitter import split_documents
from src.logger import logger


def run_ingestion(data_dir: str = "data/raw") -> list:
    logger.info("=== Démarrage pipeline d'ingestion ===")

    documents = load_documents(data_dir)
    if not documents:
        logger.error("Aucun document chargé. Vérifie le dossier data/raw/")
        return []

    chunks = split_documents(documents)

    categories = {}
    for chunk in chunks:
        cat = chunk.metadata.get("categorie", "general")
        categories[cat] = categories.get(cat, 0) + 1

    logger.info("Répartition des chunks par catégorie :")
    for cat, count in categories.items():
        logger.info(f"  {cat}: {count} chunk(s)")

    logger.info("=== Pipeline d'ingestion terminé ===")
    return chunks


if __name__ == "__main__":
    chunks = run_ingestion()

    if chunks:
        print("\n--- Exemple de chunk ---")
        print(f"Contenu : {chunks[0].page_content[:200]}")
        print(f"Métadonnées : {chunks[0].metadata}")