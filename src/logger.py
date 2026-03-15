from loguru import logger
import sys
import json
import time
from src.config import config

logger.remove()

logger.add(
    sys.stdout,
    level=config.LOG_LEVEL,
    format="<green>{time:HH:mm:ss}</green> | <level>{level}</level> | {message}"
)

logger.add(
    config.LOG_PATH,
    level="DEBUG",
    rotation="10 MB",
    retention="7 days",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {name} | {message}"
)


def log_request(query: str, agent: str, chunks_count: int, latency_ms: float):
    """Log structuré JSON pour chaque requête — utile pour monitoring."""
    entry = {
        "event": "agent_inference",
        "query": query,
        "agent": agent,
        "chunks_retrieved": chunks_count,
        "latency_ms": round(latency_ms, 2)
    }
    logger.info(json.dumps(entry, ensure_ascii=False))