"""Verifier Agent — the critic that audits every verdict before it ships.

Checks (all deterministic, all run in every mode):
  grounding        every criterion must carry a citation with a real quote
  status-logic     verdict statuses must be consistent with leaf results
  hallucinated-numbers
                   any number in a narrative must exist in the underlying
                   criteria/benefit data — prose can't invent figures
  profile-sanity   contradictory or impossible extracted facts

In live mode, narratives that fail a check are regenerated through the
reasoner (reflection loop, bounded at 2 iterations). In offline mode,
template narratives are correct by construction but are still audited —
the verifier trusts no upstream agent.
"""

import re
from typing import Callable, List, Optional

from ..models import (
    CaseProfile,
    ProgramVerdict,
    VerificationIssue,
    VerificationReport,
)
from ..telemetry import Tracer

_NUMBER_RE = re.compile(r"\d[\d.,]*")

MAX_ITERATIONS = 2


def _numbers_in(text: str) -> List[str]:
    return [n.strip(".,") for n in _NUMBER_RE.findall(text or "")]


class VerifierAgent:
    name = "verifier"

    def __init__(self, regenerate_narrative: Optional[Callable[[ProgramVerdict], str]] = None):
        self.regenerate_narrative = regenerate_narrative

    def run(
        self,
        profile: CaseProfile,
        verdicts: List[ProgramVerdict],
        tracer: Tracer,
    ) -> VerificationReport:
        iterations = 0
        issues: List[VerificationIssue] = []
        checks = 0

        for iteration in range(1, MAX_ITERATIONS + 1):
            iterations = iteration
            with tracer.span(
                self.name, "audit_pass_{}".format(iteration)
            ) as meta:
                issues = []
                checks = 0
                checks += self._check_grounding(verdicts, issues)
                checks += self._check_status_logic(verdicts, issues)
                checks += self._check_numbers(verdicts, issues)
                checks += self._check_profile_sanity(profile, issues)

                errors = [i for i in issues if i.severity == "error"]
                meta["detail"] = "{} checks, {} issues ({} errors)".format(
                    checks, len(issues), len(errors)
                )
                meta["issues"] = [i.check for i in issues]

                narrative_errors = [i for i in errors if i.check == "hallucinated_number"]
                if narrative_errors and self.regenerate_narrative and iteration < MAX_ITERATIONS:
                    # Reflection loop: rewrite offending narratives and re-audit.
                    flagged = {i.detail.split(":", 1)[0] for i in narrative_errors}
                    for verdict in verdicts:
                        if verdict.program_id in flagged:
                            verdict.narrative = self.regenerate_narrative(verdict)
                    continue
            break

        errors = [i for i in issues if i.severity == "error"]
        return VerificationReport(
            passed=not errors,
            checks_run=checks,
            issues=issues,
            iterations=iterations,
        )

    # ── individual checks ────────────────────────────────────────────

    def _check_grounding(
        self, verdicts: List[ProgramVerdict], issues: List[VerificationIssue]
    ) -> int:
        checks = 0
        for verdict in verdicts:
            for criterion in verdict.criteria:
                checks += 1
                if criterion.citation is None or not criterion.citation.quote.strip():
                    issues.append(
                        VerificationIssue(
                            severity="error",
                            check="ungrounded_criterion",
                            detail="{}: criterion '{}' has no source citation".format(
                                verdict.program_id, criterion.label
                            ),
                        )
                    )
        return checks

    def _check_status_logic(
        self, verdicts: List[ProgramVerdict], issues: List[VerificationIssue]
    ) -> int:
        checks = 0
        for verdict in verdicts:
            checks += 1
            leaf_statuses = {c.status for c in verdict.criteria}
            if verdict.status == "needs_info" and not verdict.missing_facts:
                issues.append(
                    VerificationIssue(
                        severity="error",
                        check="status_logic",
                        detail="{}: needs_info verdict without missing facts".format(
                            verdict.program_id
                        ),
                    )
                )
            if verdict.status == "not_eligible" and "not_met" not in leaf_statuses:
                issues.append(
                    VerificationIssue(
                        severity="error",
                        check="status_logic",
                        detail="{}: not_eligible verdict but no failed criterion".format(
                            verdict.program_id
                        ),
                    )
                )
        return checks

    def _check_numbers(
        self, verdicts: List[ProgramVerdict], issues: List[VerificationIssue]
    ) -> int:
        """No narrative may contain a number absent from its evidence."""
        checks = 0
        for verdict in verdicts:
            checks += 1
            allowed = set(_numbers_in(verdict.benefit) + _numbers_in(verdict.program_name))
            for criterion in verdict.criteria:
                allowed.update(_numbers_in(criterion.expected))
                allowed.update(_numbers_in(criterion.actual))
                allowed.update(_numbers_in(criterion.label))
            for number in _numbers_in(verdict.narrative):
                if number not in allowed:
                    issues.append(
                        VerificationIssue(
                            severity="error",
                            check="hallucinated_number",
                            detail="{}: narrative mentions '{}' which appears in no "
                            "criterion or benefit figure".format(
                                verdict.program_id, number
                            ),
                        )
                    )
        return checks

    def _check_profile_sanity(
        self, profile: CaseProfile, issues: List[VerificationIssue]
    ) -> int:
        checks = 3
        degree = profile.value_of("disability_degree_pct")
        if degree is not None and not (0 <= float(degree) <= 100):
            issues.append(
                VerificationIssue(
                    severity="error",
                    check="profile_sanity",
                    detail="disability_degree_pct={} is outside 0-100".format(degree),
                )
            )
        household = profile.value_of("household_size")
        children = profile.value_of("children_count")
        if household is not None and children is not None and household < children:
            issues.append(
                VerificationIssue(
                    severity="warning",
                    check="profile_sanity",
                    detail="household_size ({}) smaller than children_count ({})".format(
                        household, children
                    ),
                )
            )
        age = profile.value_of("age")
        if age is not None and (int(age) < 14 or int(age) > 120):
            issues.append(
                VerificationIssue(
                    severity="warning",
                    check="profile_sanity",
                    detail="age={} looks implausible for an applicant".format(age),
                )
            )
        return checks
