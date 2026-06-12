"""Pipeline orchestrator — the workflow that coordinates the five agents.

    guardrails → redaction → Intake → Knowledge (Foundry IQ) →
    Reasoner → Verifier (reflection loop) → ⏸ human confirmation →
    re-Reasoner on corrected facts → Verifier → Planner

The pause is deliberate: Claro never produces an action plan from facts
the person has not confirmed. Phase 1 (`analyze`) returns the extracted
profile, provisional verdicts, the verification report, and the full
reasoning trace. Phase 2 (`plan`) applies the user's corrections,
re-evaluates everything, re-verifies, and only then builds the plan.
"""

import uuid
from typing import Any, Dict, Optional

from .agents import (
    EligibilityReasoner,
    IntakeAgent,
    KnowledgeAgent,
    PlannerAgent,
    VerifierAgent,
)
from .config import settings
from .knowledge import load_corpus, make_knowledge_store
from .models import (
    AnalyzeResponse,
    CaseProfile,
    FactValue,
    PlanResponse,
)
from .providers import make_provider
from .safety import check_input, redact_pii
from .telemetry import Tracer


class Orchestrator:
    def __init__(self) -> None:
        self.corpus = load_corpus()
        self.provider = make_provider()
        self.store = make_knowledge_store(self.corpus)

        self.intake = IntakeAgent(self.provider)
        self.knowledge = KnowledgeAgent(self.store)
        self.reasoner = EligibilityReasoner(self.provider, self.corpus)
        self.verifier = VerifierAgent(regenerate_narrative=self.reasoner._narrative)
        self.planner = PlannerAgent(self.provider, self.corpus)

        self._cases: Dict[str, CaseProfile] = {}  # in-memory case state (demo scope)

    @property
    def mode(self) -> str:
        return "foundry" if settings.live else "mock"

    # ── Phase 1: analyze (ends at the human-confirmation gate) ───────

    def analyze(self, narrative: str) -> AnalyzeResponse:
        tracer = Tracer()

        with tracer.span("guardrails", "validate_input") as meta:
            check_input(narrative)
            meta["detail"] = "Input accepted ({} chars)".format(len(narrative.strip()))

        with tracer.span("safety", "redact_pii") as meta:
            redacted, redaction_count = redact_pii(narrative.strip())
            meta["detail"] = "{} PII pattern(s) redacted before any processing".format(
                redaction_count
            )

        profile = self.intake.run(redacted, redaction_count, tracer)
        candidates = self.knowledge.run(profile, tracer)
        verdicts = self.reasoner.run(profile, candidates, tracer)
        verification = self.verifier.run(profile, verdicts, tracer)

        with tracer.span("orchestrator", "human_gate") as meta:
            case_id = uuid.uuid4().hex[:12]
            self._cases[case_id] = profile
            meta["detail"] = (
                "Paused for human confirmation — no plan is produced until "
                "the person confirms or corrects the extracted facts"
            )

        return AnalyzeResponse(
            case_id=case_id,
            profile=profile,
            verdicts=verdicts,
            verification=verification,
            trace=tracer.events,
            requires_confirmation=True,
            mode=self.mode,
        )

    # ── Phase 2: plan (after human confirmation/corrections) ─────────

    def plan(self, case_id: str, corrected_facts: Optional[Dict[str, Any]] = None) -> PlanResponse:
        profile = self._cases.get(case_id)
        if profile is None:
            raise KeyError("Unknown case id: {}".format(case_id))

        tracer = Tracer()

        with tracer.span("orchestrator", "apply_confirmation") as meta:
            corrections = corrected_facts or {}
            for fact, value in corrections.items():
                profile.facts[fact] = FactValue(
                    value=value, source_quote="confirmed by user", confidence=1.0
                )
                if fact in profile.unknowns:
                    profile.unknowns.remove(fact)
            meta["detail"] = "User confirmed facts ({} correction(s) applied)".format(
                len(corrections)
            )

        candidates = self.knowledge.run(profile, tracer)
        verdicts = self.reasoner.run(profile, candidates, tracer)
        verification = self.verifier.run(profile, verdicts, tracer)
        plan = self.planner.run(verdicts, tracer)

        return PlanResponse(
            case_id=case_id,
            verdicts=verdicts,
            plan=plan,
            verification=verification,
            trace=tracer.events,
            mode=self.mode,
        )
