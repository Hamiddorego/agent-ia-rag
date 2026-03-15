import time
from src.agents.orchestrator import Orchestrator
from src.memory.memory_manager import MemoryManager


def test_orchestrator_routes_correctly():
    orch = Orchestrator()
    result = orch.chat("Combien de jours de congés ?")
    assert result["agent"] == "PolicyAgent"


def test_orchestrator_returns_chunks():
    orch = Orchestrator()
    result = orch.chat("Télétravail indemnité")
    assert result.get("chunks_count", 0) > 0


def test_memory_persists_across_turns():
    orch = Orchestrator()
    orch.chat("Combien de RTT ?")
    orch.chat("Et les congés maladie ?")
    history = orch.memory.format_history()
    assert "RTT" in history


def test_latency_under_10_seconds():
    orch = Orchestrator()
    start = time.time()
    orch.chat("Quelles sont les règles de télétravail ?")
    elapsed = time.time() - start
    assert elapsed < 10


def test_unknown_query_handled():
    orch = Orchestrator()
    result = orch.chat("Quelle est la météo aujourd'hui ?")
    assert "agent" in result
    assert "response" in result