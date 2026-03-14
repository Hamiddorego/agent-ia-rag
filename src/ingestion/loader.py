from pathlib import Path
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_core.documents import Document
from src.logger import logger


LOADERS = {
    ".txt": TextLoader,
    ".pdf": PyPDFLoader,
}

CATEGORY_MAP = {
    "conges": "conges_absences",
    "onboarding": "onboarding",
    "teletravail": "teletravail",
    "mobilite": "mobilite_interne",
    "remuneration": "remuneration",
}


def detect_category(filename: str) -> str:
    filename_lower = filename.lower()
    for keyword, category in CATEGORY_MAP.items():
        if keyword in filename_lower:
            return category
    return "general"


def load_documents(data_dir: str = "data/raw") -> list[Document]:
    docs = []
    data_path = Path(data_dir)

    for file_path in data_path.iterdir():
        suffix = file_path.suffix.lower()

        if suffix not in LOADERS:
            logger.warning(f"Format non supporté, ignoré : {file_path.name}")
            continue

        try:
            loader_class = LOADERS[suffix]

            if suffix == ".txt":
                loader = loader_class(str(file_path), encoding="utf-8")
            else:
                loader = loader_class(str(file_path))

            loaded = loader.load()

            for doc in loaded:
                doc.metadata["source"] = file_path.name
                doc.metadata["categorie"] = detect_category(file_path.name)
                doc.metadata["format"] = suffix.replace(".", "")

            docs.extend(loaded)
            logger.info(f"Chargé : {file_path.name} ({len(loaded)} page(s))")

        except Exception as e:
            logger.error(f"Erreur sur {file_path.name} : {e}")

    logger.info(f"Total documents chargés : {len(docs)}")
    return docs