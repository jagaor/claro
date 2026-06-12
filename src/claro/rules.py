"""Deterministic eligibility rule engine.

Claro's reliability cornerstone: language models extract facts and write
explanations, but eligibility verdicts are computed here, in plain Python,
from machine-readable rule trees that mirror the published program text.
No arithmetic or boolean logic is ever delegated to an LLM.

A rule tree is a nested structure of:
    {"all_of": [node, ...]}   every child must hold
    {"any_of": [node, ...]}   at least one child must hold
    {"none_of": [node, ...]}  no child may hold (disqualifiers)
or a leaf condition:
    {"fact": "monthly_income_eur", "op": "lte", "value": 1600,
     "cite": "§2.2", "label": "Monthly household income ≤ €1,600"}

Three-valued logic: a missing fact yields "unknown", never a guess.
"""

from typing import Any, Dict, List, Optional, Tuple

from .models import CaseProfile, Citation, CriterionResult

MET = "met"
NOT_MET = "not_met"
UNKNOWN = "unknown"

_OPS = {
    "eq": lambda a, b: a == b,
    "ne": lambda a, b: a != b,
    "gte": lambda a, b: float(a) >= float(b),
    "lte": lambda a, b: float(a) <= float(b),
    "gt": lambda a, b: float(a) > float(b),
    "lt": lambda a, b: float(a) < float(b),
    "in": lambda a, b: a in b,
    "is_true": lambda a, b: bool(a) is True,
    "is_false": lambda a, b: bool(a) is False,
}

_OP_TEXT = {
    "eq": "is",
    "ne": "is not",
    "gte": "is at least",
    "lte": "is at most",
    "gt": "is more than",
    "lt": "is less than",
    "in": "is one of",
    "is_true": "is yes",
    "is_false": "is no",
}


def _format_value(v: Any) -> str:
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float) and v == int(v):
        return str(int(v))
    if isinstance(v, (list, tuple)):
        return ", ".join(str(x) for x in v)
    return str(v)


def _eval_leaf(
    cond: Dict[str, Any],
    profile: CaseProfile,
    program_id: str,
    sections: Dict[str, Tuple[str, str]],
    source: str,
) -> CriterionResult:
    fact = cond["fact"]
    op = cond.get("op", "eq")
    expected = cond.get("value")
    label = cond.get("label") or "{} {} {}".format(
        fact.replace("_", " "), _OP_TEXT.get(op, op), _format_value(expected)
    )

    citation: Optional[Citation] = None
    anchor = cond.get("cite")
    if anchor and anchor in sections:
        title, text = sections[anchor]
        citation = Citation(
            program_id=program_id, section=anchor, quote=text, source=source
        )

    actual = profile.value_of(fact)
    expected_text = "{} {}".format(_OP_TEXT.get(op, op), _format_value(expected))

    if actual is None:
        return CriterionResult(
            fact=fact,
            label=label,
            status=UNKNOWN,
            expected=expected_text,
            actual="not provided",
            citation=citation,
            explanation="We don't know this about your situation yet.",
        )

    try:
        ok = _OPS[op](actual, expected)
    except (TypeError, ValueError, KeyError):
        return CriterionResult(
            fact=fact,
            label=label,
            status=UNKNOWN,
            expected=expected_text,
            actual=_format_value(actual),
            citation=citation,
            explanation="The provided value could not be compared to this rule.",
        )

    return CriterionResult(
        fact=fact,
        label=label,
        status=MET if ok else NOT_MET,
        expected=expected_text,
        actual=_format_value(actual),
        citation=citation,
        explanation=(
            "Your answer ({}) satisfies this requirement.".format(_format_value(actual))
            if ok
            else "Your answer ({}) does not satisfy this requirement.".format(
                _format_value(actual)
            )
        ),
    )


def _combine(kind: str, statuses: List[str]) -> str:
    if kind == "all_of":
        if NOT_MET in statuses:
            return NOT_MET
        if UNKNOWN in statuses:
            return UNKNOWN
        return MET
    if kind == "any_of":
        if MET in statuses:
            return MET
        if UNKNOWN in statuses:
            return UNKNOWN
        return NOT_MET
    if kind == "none_of":
        if MET in statuses:
            return NOT_MET  # a disqualifier applies
        if UNKNOWN in statuses:
            return UNKNOWN
        return MET
    raise ValueError("Unknown rule node kind: {}".format(kind))


def evaluate_tree(
    node: Dict[str, Any],
    profile: CaseProfile,
    program_id: str,
    sections: Dict[str, Tuple[str, str]],
    source: str,
) -> Tuple[str, List[CriterionResult]]:
    """Recursively evaluate a rule tree.

    Returns the aggregate status and the flat list of leaf criterion results
    (so the UI can show every requirement, citation included).
    """
    for kind in ("all_of", "any_of", "none_of"):
        if kind in node:
            child_statuses: List[str] = []
            results: List[CriterionResult] = []
            for child in node[kind]:
                status, child_results = evaluate_tree(
                    child, profile, program_id, sections, source
                )
                child_statuses.append(status)
                if kind == "none_of":
                    # Present disqualifiers from the user's perspective:
                    # a triggered disqualifier reads as a failed requirement.
                    for r in child_results:
                        if r.status == MET:
                            r.status = NOT_MET
                            r.explanation = (
                                "This rule disqualifies you: " + r.explanation
                            )
                        elif r.status == NOT_MET:
                            r.status = MET
                            r.explanation = "This disqualifier does not apply to you."
                results.extend(child_results)
            return _combine(kind, child_statuses), results

    return_status = _eval_leaf(node, profile, program_id, sections, source)
    return return_status.status, [return_status]


def missing_facts(criteria: List[CriterionResult]) -> List[str]:
    """Facts that are unknown and could change the verdict."""
    seen: List[str] = []
    for c in criteria:
        if c.status == UNKNOWN and c.fact not in seen:
            seen.append(c.fact)
    return seen


def verdict_status(aggregate: str) -> str:
    return {
        MET: "likely_eligible",
        NOT_MET: "not_eligible",
        UNKNOWN: "needs_info",
    }[aggregate]
