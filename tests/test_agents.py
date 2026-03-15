from src.agents.router import route_query, run_agent
from src.agents.specialized_agents import PolicyAgent, OnboardingAgent, SearchAgent
from src.memory.memory_manager import MemoryManager
from src.agents.orchestrator import Orchestrator


def test_router_policy():
    assert route_query("Combien de jours de congés ai-je ?") == "PolicyAgent"


def test_router_onboarding():
    assert route_query("Quelles sont les étapes d'intégration ?") == "OnboardingAgent"


def test_router_search():
    assert route_query("Parle-moi du télétravail") == "SearchAgent"


def test_policy_agent_runs():
    agent = PolicyAgent()
    result = agent.run("Combien de RTT par an ?")
    # run() retourne maintenant un dict
    assert isinstance(result, dict)
    assert "response" in result
    assert "chunks_count" in result
    assert result["chunks_count"] > 0


def test_memory_manager():
    memory = MemoryManager(k=3)
    memory.add("Question 1", "Réponse 1")
    memory.add("Question 2", "Réponse 2")
    assert len(memory.history) == 2
    history = memory.format_history()
    assert "Question 1" in history


def test_memory_limit():
    memory = MemoryManager(k=2)
    memory.add("Q1", "R1")
    memory.add("Q2", "R2")
    memory.add("Q3", "R3")
    assert len(memory.history) == 2  # max k=2
    assert memory.history[0]["query"] == "Q2"  # le plus ancien supprimé


def test_orchestrator_chat():
    orchestrator = Orchestrator()
    result = orchestrator.chat("Combien de jours de congés ?")
    assert "agent" in result
    assert "response" in result
    assert result["agent"] == "PolicyAgent"