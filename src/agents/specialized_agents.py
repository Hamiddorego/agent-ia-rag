from src.agents.base_agent import BaseAgent


class PolicyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="PolicyAgent",
            role="un expert RH spécialisé dans les politiques et règles de l'entreprise",
            category="conges_absences"
        )


class OnboardingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="OnboardingAgent",
            role="un assistant RH dédié à l'intégration des nouveaux collaborateurs",
            category="onboarding"
        )


class SearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="SearchAgent",
            role="un assistant RH généraliste capable de rechercher dans tous les documents",
            category=None  # pas de filtre — recherche globale
        )