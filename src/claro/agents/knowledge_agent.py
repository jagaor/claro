"""Knowledge Agent — grounds the case in the program corpus via Foundry IQ.

Builds a retrieval query from the structured profile (not the raw narrative,
which keeps redacted PII out of the retrieval layer), asks the knowledge
store for candidate programs **within the user's jurisdiction**, and
sanitizes retrieved passages before they can ever reach an LLM prompt
(indirect prompt-injection mitigation).

Query hints are bilingual so the offline emulator's term matching works
across corpus languages; the deterministic category boosts are language-
independent. In live mode Foundry IQ's semantic retrieval handles
cross-lingual matching natively.
"""

from typing import List

from ..models import CaseProfile, RetrievedProgram
from ..knowledge.base import KnowledgeStore
from ..safety.guardrails import sanitize_retrieved
from ..telemetry import Tracer

_QUERY_HINTS = {
    "housing_status": {"renting": "rent housing allowance alquiler vivienda ayuda"},
    "disability_status": {True: "disability support allowance discapacidad prestación"},
    "is_carer": {True: "carer caregiver allowance cuidados personas cuidadoras"},
    "employment_status": {
        "unemployed": "unemployment income food energy support desempleo paro alimentos energía"
    },
}


class KnowledgeAgent:
    name = "knowledge"

    def __init__(self, store: KnowledgeStore):
        self.store = store

    def build_query(self, profile: CaseProfile) -> str:
        parts: List[str] = ["public support programs eligibility ayudas requisitos"]
        for fact, mapping in _QUERY_HINTS.items():
            value = profile.value_of(fact)
            if value is not None and value in mapping:
                parts.append(mapping[value])
        children = profile.value_of("children_count")
        if isinstance(children, (int, float)) and children > 0:
            parts.append("children family benefit hijos familia")
        income = profile.value_of("monthly_income_eur")
        if income is not None:
            parts.append("low income assistance ingresos bajos")
        return " ".join(parts)

    def run(
        self, profile: CaseProfile, tracer: Tracer, jurisdiction: str = "alderbrook"
    ) -> List[RetrievedProgram]:
        with tracer.span(self.name, "retrieve_programs") as meta:
            query = self.build_query(profile)
            results = self.store.retrieve(profile, query, jurisdiction)

            for program in results:  # neutralize instruction-like content
                quotes = sanitize_retrieved([c.quote for c in program.passages])
                for citation, clean in zip(program.passages, quotes):
                    citation.quote = clean

            backend = self.store.name
            last_error = getattr(self.store, "last_error", None)
            if last_error:
                backend += " → local fallback ({})".format(last_error[:80])
            meta["detail"] = "Retrieved {} candidate programs via {} (jurisdiction: {})".format(
                len(results), backend, jurisdiction
            )
            meta["query"] = query
            meta["backend"] = backend
            meta["jurisdiction"] = jurisdiction
            return results
