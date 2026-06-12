"""Planner Agent — turns verified verdicts into an accessible action plan.

The plan structure is deterministic (steps, document checklist, deadlines,
citations); in live mode the Foundry model only rewrites step *prose* for
warmth and clarity, in the user's language. Order of steps follows how
caseworkers actually advise:
1. resolve unknowns (cheapest way to unlock more help),
2. submit applications for likely-eligible programs,
3. follow-ups and renewals.
"""

from typing import Dict, List

from ..i18n import t, tmap
from ..knowledge.corpus import Program
from ..models import ActionPlan, Citation, PlanStep, ProgramVerdict
from ..providers.base import ChatProvider
from ..telemetry import Tracer


class PlannerAgent:
    name = "planner"

    def __init__(self, provider: ChatProvider, corpus: Dict[str, Program]):
        self.provider = provider
        self.corpus = corpus

    def run(
        self, verdicts: List[ProgramVerdict], tracer: Tracer, locale: str = "en"
    ) -> ActionPlan:
        with tracer.span(self.name, "build_plan") as meta:
            fact_question = tmap(locale, "fact_question")
            fact_evidence = tmap(locale, "fact_evidence")

            steps: List[PlanStep] = []
            documents: List[str] = []
            deadlines: List[str] = []
            citations: List[Citation] = []
            order = 1

            # Step group 1 — resolve unknowns across all undecided programs.
            asked: List[str] = []
            for verdict in verdicts:
                if verdict.status != "needs_info":
                    continue
                for fact in verdict.missing_facts:
                    if fact in asked:
                        continue
                    asked.append(fact)
                    evidence = fact_evidence.get(fact, t(locale, "fallback_evidence"))
                    steps.append(
                        PlanStep(
                            order=order,
                            title=t(
                                locale,
                                "step_confirm_title",
                                question=fact_question.get(fact, fact),
                            ),
                            detail=t(
                                locale,
                                "step_confirm_detail",
                                evidence=evidence,
                                program=verdict.program_name,
                            ),
                            easy_read=t(locale, "step_confirm_easy", evidence=evidence),
                        )
                    )
                    order += 1

            # Step group 2 — apply to likely-eligible programs.
            for verdict in verdicts:
                if verdict.status != "likely_eligible":
                    continue
                program = self.corpus[verdict.program_id]
                how = program.sections.get("§4.1", ("", ""))[1]
                steps.append(
                    PlanStep(
                        order=order,
                        title=t(locale, "step_apply_title", program=program.name),
                        detail=t(
                            locale,
                            "step_apply_detail",
                            how=how,
                            benefit=program.benefit,
                            deadline=program.deadline_note,
                        ).strip(),
                        easy_read=t(
                            locale,
                            "step_apply_easy",
                            program=program.name,
                            deadline=program.deadline_note,
                        ),
                        program_id=program.id,
                    )
                )
                order += 1
                documents.extend(program.documents)
                if program.deadline_note:
                    deadlines.append(
                        "{}: {}".format(program.name, program.deadline_note)
                    )
                if "§4.1" in program.sections:
                    citations.append(
                        Citation(
                            program_id=program.id,
                            section="§4.1",
                            quote=program.sections["§4.1"][1],
                            source=program.source,
                        )
                    )

            # Step group 3 — keep proof of submission.
            if any(v.status == "likely_eligible" for v in verdicts):
                steps.append(
                    PlanStep(
                        order=order,
                        title=t(locale, "step_proof_title"),
                        detail=t(locale, "step_proof_detail"),
                        easy_read=t(locale, "step_proof_easy"),
                    )
                )

            deduped_documents: List[str] = []
            for document in documents:
                if document not in deduped_documents:
                    deduped_documents.append(document)

            plan = ActionPlan(
                steps=self._polish(steps, locale),
                documents=deduped_documents,
                deadlines=deadlines,
                citations=citations,
                disclaimer=t(locale, "disclaimer"),
            )
            meta["detail"] = "Plan: {} steps, {} documents, {} deadlines".format(
                len(plan.steps), len(plan.documents), len(plan.deadlines)
            )
            return plan

    def _polish(self, steps: List[PlanStep], locale: str) -> List[PlanStep]:
        """Live mode: rewrite step prose only. Structure is never altered."""
        if not self.provider.is_live:
            return steps
        language = {"en": "English", "es": "Spanish"}.get(locale, "English")
        for step in steps:
            polished = self.provider.complete(
                system=(
                    "Rewrite this instruction in 1-2 warm, plain-language "
                    "sentences in {} (CEFR B1). Keep every fact, document name, "
                    "number, and deadline exactly as given. No new claims.".format(language)
                ),
                user=step.detail,
                temperature=0.3,
                max_tokens=160,
            )
            if polished:
                step.detail = polished.strip()
        return steps
