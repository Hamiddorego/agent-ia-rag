from langchain_core.prompts import PromptTemplate

# Prompt du Router — décide quel agent utiliser
ROUTER_PROMPT = PromptTemplate(
    input_variables=["query"],
    template="""
Tu es un orchestrateur d'agents RH. Analyse la requête et retourne UNIQUEMENT
le nom de l'agent approprié, sans explication.

Agents disponibles :
- PolicyAgent   : congés, RTT, maladie, règles RH, droits des salariés
- OnboardingAgent : intégration, nouveaux arrivants, période d'essai, matériel
- SearchAgent   : recherche générale, documents, informations diverses

Requête : {query}

Agent (un seul mot) :"""
)

# Prompt des agents spécialisés
AGENT_PROMPT = PromptTemplate(
    input_variables=["role", "context", "chat_history", "question"],
    template="""
Tu es {role}.
Réponds uniquement à partir des documents RH fournis ci-dessous.
Si l'information n'est pas dans les documents, dis-le explicitement.
Langue : français. Sois concis et précis.

Documents RH :
{context}

Historique de la conversation :
{chat_history}

Question : {question}

Réponse :"""
)