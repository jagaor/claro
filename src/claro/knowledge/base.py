"""Knowledge store interface shared by Foundry IQ and the local emulator."""

from abc import ABC, abstractmethod
from typing import List

from ..models import CaseProfile, RetrievedProgram


class KnowledgeStore(ABC):
    """Where the agents look things up. One contract, two backends:

    - FoundryIQStore: Foundry IQ knowledge base (agentic retrieval, cited
      and grounded answers, built on Azure AI Search).
    - LocalKnowledgeStore: offline emulator over the same corpus so the
      whole system runs and is testable without cloud credentials.

    Retrieval is always scoped to one jurisdiction: benefit rules are
    country/region-specific, so cross-jurisdiction hits would be noise at
    best and dangerous advice at worst. In production each jurisdiction
    maps to its own Foundry IQ knowledge base.
    """

    name: str = "knowledge"

    @abstractmethod
    def retrieve(
        self, profile: CaseProfile, query: str, jurisdiction: str
    ) -> List[RetrievedProgram]:
        """Return candidate programs ranked by relevance, with citations."""
