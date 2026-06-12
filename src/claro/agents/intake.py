"""Intake Agent — turns a plain-language narrative into a structured case.

Hybrid extraction:
1. A deterministic pattern extractor always runs (works offline, fully
   testable, and is the safety net).
2. In live mode, the Foundry model performs structured JSON extraction;
   parseable LLM facts override pattern facts, and anything the model
   misses keeps the deterministic value.

Every fact records the narrative span that supports it (`source_quote`),
which the UI shows during the human confirmation step — the user always
verifies what the system understood before any plan is produced.
"""

import json
import re
from typing import Any, Dict, Optional, Tuple

from ..models import CaseProfile, FactValue
from ..providers.base import ChatProvider
from ..telemetry import Tracer

# The closed fact schema every downstream rule references.
FACT_SCHEMA = {
    "household_size": "integer — people living together as one household",
    "monthly_income_eur": "number — total net household income per month, in euros",
    "age": "integer — the applicant's age in years",
    "disability_status": "boolean — does the applicant have a recognized disability",
    "disability_degree_pct": "integer — officially recognized disability degree (%)",
    "is_carer": "boolean — does the applicant care for a dependent person",
    "children_count": "integer — dependent children in the household",
    "employment_status": "string — employed | unemployed | self_employed | retired | student",
    "housing_status": "string — renting | owner | with_family | homeless",
    "residency_years": "number — years living in the jurisdiction",
    "savings_eur": "number — household savings, in euros",
}

_WORD_NUMBERS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}

_HEURISTIC_CONFIDENCE = 0.7


def _num(text: str) -> float:
    text = text.strip().replace(",", "")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", text):  # European thousands: 1.600
        text = text.replace(".", "")
    return float(text)


def _count(token: str) -> int:
    token = token.lower()
    return _WORD_NUMBERS.get(token, int(token) if token.isdigit() else 1)


class HeuristicExtractor:
    """Deterministic, pattern-based fact extraction (English narratives)."""

    def extract(self, narrative: str) -> Dict[str, FactValue]:
        text = narrative
        lower = text.lower()
        facts: Dict[str, FactValue] = {}

        def put(fact: str, value: Any, match: Optional[re.Match] = None) -> None:
            facts[fact] = FactValue(
                value=value,
                source_quote=match.group(0).strip() if match else "",
                confidence=_HEURISTIC_CONFIDENCE,
            )

        # Income: "€950 a month", "950 euros per month", "monthly income of 950"
        m = re.search(
            r"(?:€\s?([\d.,]+)|([\d.,]+)\s?(?:€|euros?))\s?(?:net\s+)?(?:a|per|each)\s+month",
            text, re.I,
        ) or re.search(r"monthly (?:net )?income (?:of|is|around|about)?\s?€?\s?([\d.,]+)", text, re.I)
        if m:
            amount = next(g for g in m.groups() if g)
            put("monthly_income_eur", _num(amount), m)

        # Age: "I am 67", "I'm 34 years old", "34-year-old"
        m = re.search(r"\bI(?:'m| am)\s+(\d{1,2})\b(?!\s*%)", text) or re.search(
            r"\b(\d{1,2})[-\s]year[-\s]old\b", text, re.I
        )
        if m:
            put("age", int(m.group(1)), m)

        # Children: "two kids", "3 children", "my daughter"
        m = re.search(r"\b(\d+|one|two|three|four|five)\s+(?:kids?|children|child)\b", lower)
        if m:
            put("children_count", _count(m.group(1)), m)
        elif re.search(r"\bmy (?:daughter|son|child)\b", lower):
            m2 = re.search(r"\bmy (?:daughter|son|child)\b", lower)
            put("children_count", 1, m2)

        # Housing
        m = re.search(r"\b(?:we|i)\s+rent\b|\brenting\b|\bmy rent\b|\bpay(?:ing)?\s.{0,20}rent\b", lower)
        if m:
            put("housing_status", "renting", m)
        else:
            m = re.search(r"\bown (?:my|our) (?:home|house|flat|apartment)\b", lower)
            if m:
                put("housing_status", "owner", m)

        # Disability: status + optional degree
        m = re.search(r"disability (?:degree|rating) of (\d{1,3})\s?%", lower) or re.search(
            r"(\d{1,3})\s?% disability", lower
        )
        if m:
            put("disability_degree_pct", int(m.group(1)), m)
            put("disability_status", True, m)
        elif re.search(r"\bdisab(?:led|ility)\b", lower):
            m2 = re.search(r"\bdisab(?:led|ility)\b", lower)
            put("disability_status", True, m2)

        # Carer
        m = re.search(
            r"\b(?:i (?:care|look after)|caring) for (?:my|an?) "
            r"(?:mother|father|mom|dad|parent|grandmother|grandfather|husband|wife|son|daughter|relative)",
            lower,
        ) or re.search(r"\b(?:full-time )?care(?:r|giver)\b", lower)
        if m:
            put("is_carer", True, m)

        # Employment
        if re.search(r"\b(?:lost my job|unemployed|out of work|jobless)\b", lower):
            m = re.search(r"\b(?:lost my job|unemployed|out of work|jobless)\b", lower)
            put("employment_status", "unemployed", m)
        elif re.search(r"\bretired\b", lower):
            put("employment_status", "retired", re.search(r"\bretired\b", lower))
        elif re.search(r"\bself[-\s]employed|freelancer?\b", lower):
            put("employment_status", "self_employed", re.search(r"\bself[-\s]employed|freelancer?\b", lower))
        elif re.search(r"\b(?:i work|my job|employed|part[-\s]time)\b", lower):
            put("employment_status", "employed", re.search(r"\b(?:i work|my job|employed|part[-\s]time)\b", lower))

        # Student
        if re.search(r"\b(?:university|college) student\b|\bI(?:'m| am) (?:a )?student\b", lower):
            m = re.search(r"\b(?:university|college) student\b|\bI(?:'m| am) (?:a )?student\b", lower)
            put("employment_status", "student", m)

        # Household size: explicit, or derived from partner + children
        m = re.search(r"\b(?:household|family) of (\d+|one|two|three|four|five|six)\b", lower)
        if m:
            put("household_size", _count(m.group(1)), m)
        else:
            partner = re.search(r"\bmy (?:wife|husband|partner)\b", lower)
            single = re.search(r"\b(?:single (?:mother|father|mom|dad|parent)|on my own)\b", lower)
            kids = facts.get("children_count")
            if kids is not None and partner:
                put("household_size", 2 + int(kids.value), partner)
            elif kids is not None and single:
                put("household_size", 1 + int(kids.value), single)

        # Residency: "lived here for 12 years"
        m = re.search(r"\blive[d]? (?:here|in \w+) for (\d{1,2}) years\b", lower)
        if m:
            put("residency_years", float(m.group(1)), m)

        # Savings: "€2,000 in savings", "savings of €2000"
        m = re.search(r"€\s?([\d.,]+)\s+in savings|savings of\s+€?\s?([\d.,]+)", lower)
        if m:
            amount = next(g for g in m.groups() if g)
            put("savings_eur", _num(amount), m)

        return facts


_LLM_SYSTEM = """You extract structured facts from a person's description of their \
life situation, to screen public support programs. Respond ONLY with a JSON object. \
Allowed keys and meanings:
{schema}
Rules: include a key only when the text clearly supports it; never guess; for each \
key output {{"value": <value>, "source_quote": "<short exact quote>"}}. No extra keys, \
no commentary."""


class IntakeAgent:
    name = "intake"

    def __init__(self, provider: ChatProvider):
        self.provider = provider
        self.heuristic = HeuristicExtractor()

    def run(self, narrative_redacted: str, redactions: int, tracer: Tracer) -> CaseProfile:
        with tracer.span(self.name, "extract_facts") as meta:
            facts = self.heuristic.extract(narrative_redacted)
            method = "deterministic patterns"

            if self.provider.is_live:
                llm_facts = self._llm_extract(narrative_redacted)
                if llm_facts:
                    facts.update(llm_facts)  # model wins; patterns fill gaps
                    method = "Foundry LLM + deterministic backstop"
                else:
                    method = "deterministic fallback (LLM unavailable)"

            unknowns = [k for k in FACT_SCHEMA if k not in facts]
            meta["detail"] = "Extracted {} facts via {}; {} unknown".format(
                len(facts), method, len(unknowns)
            )
            meta["facts"] = sorted(facts.keys())

            return CaseProfile(
                facts=facts,
                unknowns=unknowns,
                narrative_redacted=narrative_redacted,
                redactions=redactions,
            )

    def _llm_extract(self, narrative: str) -> Optional[Dict[str, FactValue]]:
        schema_text = "\n".join("- {}: {}".format(k, v) for k, v in FACT_SCHEMA.items())
        raw = self.provider.complete(
            system=_LLM_SYSTEM.format(schema=schema_text),
            user=narrative,
            json_response=True,
            temperature=0.0,
        )
        if not raw:
            return None
        try:
            data = json.loads(raw)
        except ValueError:
            return None

        facts: Dict[str, FactValue] = {}
        for key, payload in data.items():
            if key not in FACT_SCHEMA:
                continue  # schema-closed: ignore anything not in the contract
            if isinstance(payload, dict) and "value" in payload:
                facts[key] = FactValue(
                    value=payload["value"],
                    source_quote=str(payload.get("source_quote", ""))[:200],
                    confidence=0.9,
                )
        return facts or None
