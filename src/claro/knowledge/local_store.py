"""Offline knowledge store — a faithful emulator of the Foundry IQ contract.

Benefit screening must consider every program of the user's jurisdiction
(missing one means a family misses money they're entitled to), so retrieval
returns that jurisdiction's full corpus ranked by relevance, each program
carrying its best-matching passages as citations. Scoring is a simple TF
match over query terms plus fact-driven category boosts; deterministic by
design so tests and evals are reproducible. Works identically for any
corpus language (tokens are just unicode words).
"""

import math
import re
from typing import Dict, List

from ..models import CaseProfile, Citation, RetrievedProgram
from .base import KnowledgeStore
from .corpus import Program

_TOKEN_RE = re.compile(r"[^\W\d_]{3,}", re.UNICODE)

# Profile facts that signal relevance to program categories
# (categories are language/jurisdiction independent).
_FACT_BOOSTS = {
    "housing_status": {"renting": ["housing"]},
    "disability_status": {True: ["disability", "carer"]},
    "is_carer": {True: ["carer"]},
    "children_count": {"_positive": ["family", "food"]},
    "employment_status": {"unemployed": ["food", "energy"]},
}


def _tokens(text: str) -> List[str]:
    return [t.lower() for t in _TOKEN_RE.findall(text)]


class LocalKnowledgeStore(KnowledgeStore):
    name = "local-emulator"

    def __init__(self, corpus: Dict[str, Program]):
        self.corpus = corpus

    def _boost(self, profile: CaseProfile, category: str) -> float:
        boost = 0.0
        for fact, mapping in _FACT_BOOSTS.items():
            value = profile.value_of(fact)
            if value is None:
                continue
            for trigger, categories in mapping.items():
                hit = (
                    isinstance(value, (int, float)) and value > 0
                    if trigger == "_positive"
                    else value == trigger
                )
                if hit and category in categories:
                    boost += 2.0
        return boost

    def retrieve(
        self, profile: CaseProfile, query: str, jurisdiction: str
    ) -> List[RetrievedProgram]:
        query_terms = set(_tokens(query))
        results: List[RetrievedProgram] = []

        for program in self.corpus.values():
            if program.jurisdiction_id != jurisdiction:
                continue
            doc_tokens = _tokens(program.name + " " + program.summary + " " + program.body)
            tf = sum(1 for t in doc_tokens if t in query_terms)
            score = math.log1p(tf) + self._boost(profile, program.category)

            # Best-matching sections become the grounding citations.
            scored_sections = []
            for anchor, (title, text) in program.sections.items():
                overlap = len(query_terms & set(_tokens(title + " " + text)))
                scored_sections.append((overlap, anchor, title, text))
            scored_sections.sort(key=lambda s: (-s[0], s[1]))

            passages = [
                Citation(
                    program_id=program.id,
                    section=anchor,
                    quote=text,
                    source=program.source,
                )
                for _, anchor, _, text in scored_sections[:2]
            ]
            results.append(
                RetrievedProgram(
                    program_id=program.id,
                    name=program.name,
                    summary=program.summary,
                    score=round(score, 3),
                    passages=passages,
                )
            )

        results.sort(key=lambda r: -r.score)
        return results
