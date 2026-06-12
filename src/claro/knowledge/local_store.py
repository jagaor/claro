"""Offline knowledge store — a faithful emulator of the Foundry IQ contract.

Benefit screening must consider every program (missing one means a family
misses money they're entitled to), so retrieval returns the full corpus
ranked by relevance, each program carrying its best-matching passages as
citations. Scoring is a simple TF match over query terms plus fact-driven
boosts; deterministic by design so tests and evals are reproducible.
"""

import math
import re
from typing import Dict, List

from ..models import CaseProfile, Citation, RetrievedProgram
from .base import KnowledgeStore
from .corpus import Program

_TOKEN_RE = re.compile(r"[a-zA-Z]{3,}")

# Profile facts that signal relevance to specific programs.
_FACT_BOOSTS = {
    "housing_status": {"renting": ["housing-support"]},
    "disability_status": {True: ["disability-support", "carer-allowance"]},
    "is_carer": {True: ["carer-allowance"]},
    "children_count": {"_positive": ["child-family-benefit", "food-assistance"]},
    "employment_status": {"unemployed": ["food-assistance", "energy-bill-relief"]},
}


def _tokens(text: str) -> List[str]:
    return [t.lower() for t in _TOKEN_RE.findall(text)]


class LocalKnowledgeStore(KnowledgeStore):
    name = "local-emulator"

    def __init__(self, corpus: Dict[str, Program]):
        self.corpus = corpus

    def _boost(self, profile: CaseProfile, program_id: str) -> float:
        boost = 0.0
        for fact, mapping in _FACT_BOOSTS.items():
            value = profile.value_of(fact)
            if value is None:
                continue
            for trigger, ids in mapping.items():
                hit = (
                    isinstance(value, (int, float)) and value > 0
                    if trigger == "_positive"
                    else value == trigger
                )
                if hit and program_id in ids:
                    boost += 2.0
        return boost

    def retrieve(self, profile: CaseProfile, query: str) -> List[RetrievedProgram]:
        query_terms = set(_tokens(query))
        results: List[RetrievedProgram] = []

        for program in self.corpus.values():
            doc_tokens = _tokens(program.name + " " + program.summary + " " + program.body)
            tf = sum(1 for t in doc_tokens if t in query_terms)
            score = math.log1p(tf) + self._boost(profile, program.id)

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
