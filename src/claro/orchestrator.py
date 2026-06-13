"""Pipeline orchestrator — the workflow that coordinates the five agents.

    guardrails → redaction → Intake → derive thresholds → Knowledge
    (Foundry IQ) → Reasoner → Verifier (reflection loop) →
    ⏸ human confirmation → re-derive → re-Reasoner → Verifier → Planner

The pause is deliberate: Claro never produces an action plan from facts
the person has not confirmed. Phase 1 (`analyze`) returns the extracted
profile, provisional verdicts, the verification report, and the full
reasoning trace. Phase 2 (`plan`) applies the user's corrections,
re-evaluates everything, re-verifies, and only then builds the plan.

Every case carries its locale (conversation language) and jurisdiction
(country + region). Benefit rules are location-specific, so the chosen
jurisdiction resolves to the set of corpora that apply (state + region,
stacked) and scopes retrieval and reasoning; locale scopes every string a
person will read.
"""

import uuid
from typing import Any, Dict, List, Optional, Tuple

from .agents import (
    EligibilityReasoner,
    IntakeAgent,
    KnowledgeAgent,
    PlannerAgent,
    VerifierAgent,
)
from .config import settings
from .i18n import normalize_locale, t
from .knowledge import load_corpus, make_knowledge_store
from .knowledge.corpus import resolve_jurisdiction, selectable_jurisdictions
from .legal import derive_facts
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

        # In-memory case state (demo scope): profile + locale + jurisdiction.
        self._cases: Dict[str, Tuple[CaseProfile, str, Dict[str, Any]]] = {}

    @property
    def mode(self) -> str:
        return "foundry" if settings.live else "mock"

    def jurisdictions(self):
        return selectable_jurisdictions()

    def _resolve(self, jurisdiction_id: str) -> Dict[str, Any]:
        jurisdiction = resolve_jurisdiction(jurisdiction_id)
        if jurisdiction is None:
            raise KeyError("Unknown jurisdiction: {}".format(jurisdiction_id))
        return jurisdiction

    # ── Phase 1: analyze (ends at the human-confirmation gate) ───────

    def analyze(
        self, narrative: str, locale: str = "es", jurisdiction: str = "es-andalucia"
    ) -> AnalyzeResponse:
        jur = self._resolve(jurisdiction)
        locale = normalize_locale(locale or jur["locale"])
        includes: List[str] = jur["includes"]
        tracer = Tracer()

        with tracer.span("guardrails", "validate_input") as meta:
            check_input(narrative, locale)
            meta["detail"] = "Input accepted ({} chars, locale={}, jurisdiction={})".format(
                len(narrative.strip()), locale, jur.get("label_es", jur["id"])
            )

        with tracer.span("safety", "redact_pii") as meta:
            redacted, redaction_count = redact_pii(narrative.strip())
            meta["detail"] = "{} PII pattern(s) redacted before any processing".format(
                redaction_count
            )

        profile = self.intake.run(redacted, redaction_count, tracer)
        self._derive(profile, tracer)
        candidates = self.knowledge.run(profile, tracer, includes)
        verdicts = self.reasoner.run(profile, candidates, tracer, locale)
        verification = self.verifier.run(profile, verdicts, tracer)

        with tracer.span("orchestrator", "human_gate") as meta:
            case_id = uuid.uuid4().hex[:12]
            self._cases[case_id] = (profile, locale, jur)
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
            locale=locale,
            jurisdiction=jur["id"],
        )

    # ── Phase 2: plan (after human confirmation/corrections) ─────────

    def plan(self, case_id: str, corrected_facts: Optional[Dict[str, Any]] = None) -> PlanResponse:
        case = self._cases.get(case_id)
        if case is None:
            raise KeyError("Unknown case id: {}".format(case_id))
        profile, locale, jur = case

        tracer = Tracer()

        with tracer.span("orchestrator", "apply_confirmation") as meta:
            corrections = corrected_facts or {}
            for fact, value in corrections.items():
                profile.facts[fact] = FactValue(
                    value=value, source_quote=t(locale, "confirmed_by_user"), confidence=1.0
                )
                if fact in profile.unknowns:
                    profile.unknowns.remove(fact)
            meta["detail"] = "User confirmed facts ({} correction(s) applied)".format(
                len(corrections)
            )

        self._derive(profile, tracer)  # recompute thresholds from confirmed facts
        candidates = self.knowledge.run(profile, tracer, jur["includes"])
        verdicts = self.reasoner.run(profile, candidates, tracer, locale)
        verification = self.verifier.run(profile, verdicts, tracer)
        plan = self.planner.run(verdicts, tracer, locale)

        return PlanResponse(
            case_id=case_id,
            verdicts=verdicts,
            plan=plan,
            verification=verification,
            trace=tracer.events,
            mode=self.mode,
            locale=locale,
            jurisdiction=jur["id"],
        )

    # ── shared step ──────────────────────────────────────────────────

    def _derive(self, profile: CaseProfile, tracer: Tracer) -> None:
        """Compute household-dependent legal thresholds (deterministic)."""
        with tracer.span("legal", "derive_thresholds") as meta:
            derived = derive_facts(profile)
            if derived:
                meta["detail"] = "Computed {} legal threshold(s) from household data: {}".format(
                    len(derived), ", ".join(sorted(derived))
                )
            else:
                meta["detail"] = (
                    "No thresholds computed yet (household size unknown) — "
                    "income-ceiling criteria will read as 'needs more info'"
                )
