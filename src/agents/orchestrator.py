import time
from src.agents.router import run_agent
from src.memory.memory_manager import MemoryManager
from src.logger import logger, log_request


class Orchestrator:
    def __init__(self):
        self.memory = MemoryManager(k=5)
        logger.info("[Orchestrator] Initialisé")

    def chat(self, query: str) -> dict:
        start = time.time()

        chat_history = self.memory.format_history()
        result = run_agent(query, chat_history)

        # Log structuré
        latency = (time.time() - start) * 1000
        log_request(
            query=query,
            agent=result["agent"],
            chunks_count=result.get("chunks_count", 0),
            latency_ms=latency
        )

        self.memory.add(query, result["response"][:200])
        return result