"""Planner Agent — turns verified verdicts into an accessible action plan.

The plan structure is deterministic (steps, document checklist, deadlines,
citations); in live mode the Foundry model only rewrites step *prose* for
warmth and clarity. Order of steps follows how caseworkers actually advise:
1. resolve unknowns (cheapest way to unlock more help),
2. submit applications for likely-eligible programs,
3. follow-ups and renewals.
"""

from typing import Dict, List

from ..knowledge.corpus import Program
from ..models import ActionPlan, Citation, PlanStep, ProgramVerdict
from ..providers.base import ChatProvider
from ..telemetry import Tracer

DISCLAIMER = (
    "Claro is an AI assistant and this plan is guidance, not a decision. "
    "Final eligibility is always determined by the issuing agency. "
    "This demo uses a fictional sample corpus (Alderbrook)."
)

# Which document typically proves a fact the system still needs.
_FACT_EVIDENCE = {
    "monthly_income_eur": "Recent payslips or a bank statement showing monthly income",
    "household_size": "Municipal registration certificate listing household members",
    "age": "ID document showing date of birth",
    "disability_status": "Official disability recognition certificate",
    "disability_degree_pct": "Official disability certificate stating the degree (%)",
    "is_carer": "Care arrangement statement or dependent's certificate",
    "children_count": "Family book or birth certificates",
    "employment_status": "Employment contract or unemployment registration",
    "housing_status": "Rental contract or property deed",
    "residency_years": "Historical municipal registration certificate",
    "savings_eur": "Bank statement showing current balance",
}

_FACT_QUESTION = {
    "monthly_income_eur": "your total household income per month",
    "household_size": "how many people live in your household",
    "age": "your age",
    "disability_status": "whether you have a recognized disability",
    "disability_degree_pct": "your recognized disability degree (%)",
    "is_carer": "whether you care for a dependent person",
    "children_count": "how many dependent children live with you",
    "employment_status": "your current work situation",
    "housing_status": "whether you rent or own your home",
    "residency_years": "how long you have lived in the area",
    "savings_eur": "your household savings",
}


class PlannerAgent:
    name = "planner"

    def __init__(self, provider: ChatProvider, corpus: Dict[str, Program]):
        self.provider = provider
        self.corpus = corpus

    def run(self, verdicts: List[ProgramVerdict], tracer: Tracer) -> ActionPlan:
        with tracer.span(self.name, "build_plan") as meta:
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
                    evidence = _FACT_EVIDENCE.get(fact, "A document that proves this")
                    steps.append(
                        PlanStep(
                            order=order,
                            title="Confirm {}".format(_FACT_QUESTION.get(fact, fact)),
                            detail="{}. Once confirmed, Claro can settle your "
                            "eligibility for {}.".format(evidence, verdict.program_name),
                            easy_read="Find this paper: {}.".format(evidence),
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
                        title="Apply for {}".format(program.name),
                        detail="{} Benefit: {}. {}".format(
                            how, program.benefit, program.deadline_note
                        ).strip(),
                        easy_read="Ask for this help: {}. {}".format(
                            program.name, program.deadline_note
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
                        title="Keep proof of every application",
                        detail="Save submission receipts and reference numbers; "
                        "agencies may take weeks to reply and proof protects "
                        "your application date.",
                        easy_read="Keep all papers and receipts in one folder.",
                    )
                )

            deduped_documents: List[str] = []
            for document in documents:
                if document not in deduped_documents:
                    deduped_documents.append(document)

            plan = ActionPlan(
                steps=self._polish(steps),
                documents=deduped_documents,
                deadlines=deadlines,
                citations=citations,
                disclaimer=DISCLAIMER,
            )
            meta["detail"] = "Plan: {} steps, {} documents, {} deadlines".format(
                len(plan.steps), len(plan.documents), len(plan.deadlines)
            )
            return plan

    def _polish(self, steps: List[PlanStep]) -> List[PlanStep]:
        """Live mode: rewrite step prose only. Structure is never altered."""
        if not self.provider.is_live:
            return steps
        for step in steps:
            polished = self.provider.complete(
                system=(
                    "Rewrite this instruction in 1-2 warm, plain-language "
                    "sentences (B1 English). Keep every fact, document name, "
                    "number, and deadline exactly as given. No new claims."
                ),
                user=step.detail,
                temperature=0.3,
                max_tokens=160,
            )
            if polished:
                step.detail = polished.strip()
        return steps
