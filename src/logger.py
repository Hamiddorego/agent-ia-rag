from loguru import logger
import sys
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