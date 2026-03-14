from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", "openai")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    EMBEDDING_MODEL_OPENAI = "text-embedding-3-small"
    EMBEDDING_MODEL_HF = "sentence-transformers/paraphrase-multilingual-mpnet-base-v2"

    FAISS_INDEX_PATH = os.getenv("FAISS_INDEX_PATH", "data/faiss_index")
    CHUNK_SIZE = 512
    CHUNK_OVERLAP = 64

    LLM_MODEL = "gpt-4o-mini"
    LLM_TEMPERATURE = 0.0

    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_PATH = "logs/app.log"

config = Config()