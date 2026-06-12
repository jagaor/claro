"""Typed data contracts shared by every agent in the pipeline.

Python 3.9 compatible (typing.Optional / List instead of PEP 604 unions).
"""

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

# ── Case intake ──────────────────────────────────────────────────────


class FactValue(BaseModel):
    """A single structured fact extracted from the user's narrative."""

    value: Any
    source_quote: str = ""  # span of the narrative that supports the fact
    confidence: float = 1.0  # 0..1; heuristic extraction reports lower values


class CaseProfile(BaseModel):
    """Everything the system knows about the person's situation."""

    facts: Dict[str, FactValue] = Field(default_factory=dict)
    unknowns: List[str] = Field(default_factory=list)
    narrative_redacted: str = ""
    redactions: int = 0

    def value_of(self, fact: str) -> Optional[Any]:
        fv = self.facts.get(fact)
        return None if fv is None else fv.value


# ── Knowledge retrieval (Foundry IQ / local emulator) ────────────────


class Citation(BaseModel):
    """A grounded reference into the knowledge corpus."""

    program_id: str
    section: str  # e.g. "§2.1"
    quote: str  # the exact passage backing the claim
    source: str  # document title


class RetrievedProgram(BaseModel):
    """One candidate program returned by the knowledge layer."""

    program_id: str
    name: str
    summary: str
    score: float
    passages: List[Citation] = Field(default_factory=list)


# ── Deterministic eligibility reasoning ──────────────────────────────


class CriterionResult(BaseModel):
    """Outcome of checking one eligibility criterion against the profile."""

    fact: str
    label: str  # human-readable requirement, e.g. "Monthly income ≤ €1,600"
    status: str  # "met" | "not_met" | "unknown"
    expected: str
    actual: str
    citation: Optional[Citation] = None
    explanation: str = ""


class ProgramVerdict(BaseModel):
    """Aggregate eligibility verdict for one program."""

    program_id: str
    program_name: str
    benefit: str
    status: str  # "likely_eligible" | "not_eligible" | "needs_info"
    criteria: List[CriterionResult] = Field(default_factory=list)
    missing_facts: List[str] = Field(default_factory=list)
    narrative: str = ""  # plain-language explanation of the verdict
    easy_read: str = ""  # easy-read (short sentences) version


# ── Verification ─────────────────────────────────────────────────────


class VerificationIssue(BaseModel):
    severity: str  # "error" | "warning"
    check: str
    detail: str


class VerificationReport(BaseModel):
    passed: bool
    checks_run: int
    issues: List[VerificationIssue] = Field(default_factory=list)
    iterations: int = 1


# ── Action plan ──────────────────────────────────────────────────────


class PlanStep(BaseModel):
    order: int
    title: str
    detail: str
    easy_read: str
    program_id: Optional[str] = None


class ActionPlan(BaseModel):
    steps: List[PlanStep] = Field(default_factory=list)
    documents: List[str] = Field(default_factory=list)  # deduplicated checklist
    deadlines: List[str] = Field(default_factory=list)
    citations: List[Citation] = Field(default_factory=list)
    disclaimer: str = ""


# ── Telemetry / reasoning trace ──────────────────────────────────────


class TraceEvent(BaseModel):
    seq: int
    agent: str
    step: str
    detail: str
    duration_ms: float = 0.0
    meta: Dict[str, Any] = Field(default_factory=dict)


# ── API payloads ─────────────────────────────────────────────────────


class AnalyzeRequest(BaseModel):
    narrative: str
    locale: str = "es"  # language of the conversation (en | es)
    jurisdiction: str = "es-andalucia"  # País·Comunidad selected by the user


class AnalyzeResponse(BaseModel):
    case_id: str
    profile: CaseProfile
    verdicts: List[ProgramVerdict]
    verification: VerificationReport
    trace: List[TraceEvent]
    requires_confirmation: bool = True
    mode: str = "mock"
    locale: str = "es"
    jurisdiction: str = "es-andalucia"


class PlanRequest(BaseModel):
    case_id: str
    corrected_facts: Dict[str, Any] = Field(default_factory=dict)


class PlanResponse(BaseModel):
    case_id: str
    verdicts: List[ProgramVerdict]
    plan: ActionPlan
    verification: VerificationReport
    trace: List[TraceEvent]
    mode: str = "mock"
    locale: str = "es"
    jurisdiction: str = "es-andalucia"
