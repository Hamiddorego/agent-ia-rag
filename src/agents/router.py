from src.agents.specialized_agents import PolicyAgent, OnboardingAgent, SearchAgent
from src.prompts.templates import ROUTER_PROMPT
from src.logger import logger


AGENTS = {
    "PolicyAgent": PolicyAgent(),
    "OnboardingAgent": OnboardingAgent(),
    "SearchAgent": SearchAgent(),
}


def route_query(query: str) -> str:
    """
    Détermine quel agent utiliser via des règles keywords.
    Retourne le nom de l'agent sélectionné.
    """
    query_lower = query.lower()

    # Règles de routing par mots-clés
    policy_keywords = ["congé", "conges", "rtt", "maladie", "absence",
                       "droit", "règle", "politique", "préavis"]
    onboarding_keywords = ["onboarding", "intégration", "integration", "nouveau", "arrivant",
                           "période d'essai", "matériel", "accueil"]

    if any(kw in query_lower for kw in policy_keywords):
        agent_name = "PolicyAgent"
    elif any(kw in query_lower for kw in onboarding_keywords):
        agent_name = "OnboardingAgent"
    else:
        agent_name = "SearchAgent"

    logger.info(f"[Router] Requête → {agent_name}")
    return agent_name


def run_agent(query: str, chat_history: str = "") -> dict:
    """
    Route la requête et exécute l'agent approprié.
    Retourne un dict avec l'agent utilisé et la réponse.
    """
    agent_name = route_query(query)
    agent = AGENTS[agent_name]
    response = agent.run(query, chat_history)

    return {
        "agent": agent_name,
        "query": query,
        "response": response
    }