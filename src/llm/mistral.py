from huggingface_hub import InferenceClient
from src.config import config
from src.logger import logger


def generate_response(prompt: str) -> str:
    """
    Génère une réponse via HuggingFace Inference Providers.
    Utilise meta-llama/Meta-Llama-3-8B-Instruct (gratuit).
    """
    try:
        client = InferenceClient(
            provider="novita",
            api_key=config.HUGGINGFACE_API_TOKEN,
        )

        logger.info("[LLM] Appel LLM via HuggingFace Inference Providers...")

        response = client.chat.completions.create(
            model="meta-llama/Meta-Llama-3-8B-Instruct",
            messages=[
                {
                    "role": "system",
                    "content": "Tu es un assistant RH expert. Réponds uniquement en français, de façon concise et précise."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=512,
            temperature=0.1,
        )

        result = response.choices[0].message.content.strip()
        logger.info(f"[LLM] Réponse reçue ({len(result)} caractères)")
        return result

    except Exception as e:
        logger.error(f"[LLM] Erreur : {e}")
        return f"Erreur lors de la génération : {str(e)}"