"""Eligibility Reasoner — multi-step verdicts, computed not guessed.

For every candidate program:
1. load its machine-readable rule tree (mirrors the published text),
2. evaluate each criterion against the profile with three-valued logic
   (met / not met / unknown) using the deterministic engine,
3. attach the section citation that justifies each criterion,
4. write a plain-language and an easy-read narrative for the verdict in
   the user's language (LLM-polished in live mode, template-generated
   offline — the verdict itself never changes, only the prose).
"""

from typing import Dict, List

from ..i18n import t, tmap
from ..knowledge.corpus import Program
from ..models import CaseProfile, ProgramVerdict, RetrievedProgram
from ..providers.base import ChatProvider
from ..rules import evaluate_tree, missing_facts, verdict_status
from ..telemetry import Tracer


class EligibilityReasoner:
    name = "reasoner"

    def __init__(self, provider: ChatProvider, corpus: Dict[str, Program]):
        self.provider = provider
        self.corpus = corpus

    def run(
        self,
        profile: CaseProfile,
        candidates: List[RetrievedProgram],
        tracer: Tracer,
        locale: str = "en",
    ) -> List[ProgramVerdict]:
        verdicts: List[ProgramVerdict] = []
        for candidate in candidates:
            program = self.corpus.get(candidate.program_id)
            if program is None or not program.eligibility:
                continue
            with tracer.span(
                self.name, "evaluate:{}".format(program.id)
            ) as meta:
                aggregate, criteria = evaluate_tree(
                    program.eligibility,
                    profile,
                    program.id,
                    program.sections,
                    program.source,
                    locale,
                )
                status = verdict_status(aggregate)
                verdict = ProgramVerdict(
                    program_id=program.id,
                    program_name=program.name,
                    benefit=program.benefit,
                    status=status,
                    criteria=criteria,
                    missing_facts=missing_facts(criteria),
                )
                verdict.narrative = self._narrative(verdict, locale)
                verdict.easy_read = self._easy_read(verdict, locale)
                meta["detail"] = "{}: {} ({} criteria, {} unknown)".format(
                    program.name, status, len(criteria), len(verdict.missing_facts)
                )
                meta["status"] = status
                verdicts.append(verdict)

        order = {"likely_eligible": 0, "needs_info": 1, "not_eligible": 2}
        verdicts.sort(key=lambda v: order[v.status])
        return verdicts

    # ── narrative generation (prose only; never alters the verdict) ──

    def _narrative(self, verdict: ProgramVerdict, locale: str = "en") -> str:
        base = tmap(locale, "verdict")[verdict.status].format(name=verdict.program_name)
        details: List[str] = []
        for c in verdict.criteria:
            if c.status == "not_met":
                details.append(t(locale, "crit_failed", label=c.label, actual=c.actual))
            elif c.status == "unknown":
                details.append(t(locale, "crit_unknown", label=c.label))

        if self.provider.is_live:
            language = {"en": "English", "es": "Spanish"}.get(locale, "English")
            polished = self.provider.complete(
                system=(
                    "Rewrite the following eligibility result as 2-3 short, warm, "
                    "plain-language sentences in {} (CEFR B1). You MUST keep the "
                    "verdict and every factual detail exactly as given. Do not "
                    "add new claims, numbers, or programs.".format(language)
                ),
                user=base + "\n" + "\n".join(details),
                temperature=0.3,
                max_tokens=220,
            )
            if polished:
                return polished.strip()

        return " ".join([base] + details) if details else base

    def _easy_read(self, verdict: ProgramVerdict, locale: str = "en") -> str:
        lines = [tmap(locale, "easy")[verdict.status].format(name=verdict.program_name)]
        for c in verdict.criteria:
            if c.status == "unknown":
                lines.append(t(locale, "easy_tell_us", label=c.label))
        return " ".join(lines)
