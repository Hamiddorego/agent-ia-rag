from src.ingestion.loader import load_documents, detect_category
from src.ingestion.splitter import split_documents
from src.ingestion.pipeline import run_ingestion


def test_detect_category():
    assert detect_category("politique_conges.txt") == "conges_absences"
    assert detect_category("guide_onboarding.txt") == "onboarding"
    assert detect_category("charte_teletravail.txt") == "teletravail"
    assert detect_category("document_inconnu.txt") == "general"


def test_load_documents():
    docs = load_documents("data/raw")
    assert len(docs) > 0
    for doc in docs:
        assert "source" in doc.metadata
        assert "categorie" in doc.metadata


def test_split_documents():
    docs = load_documents("data/raw")
    chunks = split_documents(docs)
    assert len(chunks) >= len(docs)
    for chunk in chunks:
        assert "chunk_id" in chunk.metadata


def test_pipeline_returns_chunks():
    chunks = run_ingestion("data/raw")
    assert len(chunks) > 0