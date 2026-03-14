from langchain_community.embeddings import FastEmbedEmbeddings
from src.logger import logger


def get_embeddings():
    logger.info("Chargement du modèle FastEmbed...")
    embeddings = FastEmbedEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    logger.info("Modèle chargé avec succès")
    return embeddings