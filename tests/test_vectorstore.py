from src.ingestion.pipeline import run_ingestion
from src.vectorstore.store import build_vectorstore, load_vectorstore, search


def test_build_vectorstore():
    chunks = run_ingestion("data/raw")
    vectorstore = build_vectorstore(chunks)
    assert vectorstore is not None


def test_load_vectorstore():
    vectorstore = load_vectorstore()
    assert vectorstore is not None


def test_search_returns_results():
    results = search("congés payés", k=2)
    assert len(results) > 0
    assert results[0].page_content != ""


def test_search_with_filter():
    results = search("jours de repos", k=2, filter_category="conges_absences")
    assert len(results) > 0
    for doc in results:
        assert doc.metadata.get("categorie") == "conges_absences"