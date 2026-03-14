from src.config import config

def test_config_loads():
    assert config.CHUNK_SIZE == 512
    assert config.CHUNK_OVERLAP == 64
    assert config.FAISS_INDEX_PATH == "data/faiss_index"

def test_logger_imports():
    from src.logger import logger
    logger.info("Test log OK")