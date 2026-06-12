"""Run the full Claro pipeline from the terminal.

Usage:
    python scripts/demo_cli.py                 # built-in sample case
    python scripts/demo_cli.py "your story"    # your own narrative
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from claro.orchestrator import Orchestrator  # noqa: E402

SAMPLE = (
    "I'm a single mother with two kids. I lost my job last month. "
    "We rent a small flat and my income is about €950 a month now. "
    "I am 34 and have lived here for 10 years."
)

STATUS_ICON = {"likely_eligible": "✅", "not_eligible": "❌", "needs_info": "❓"}


def main() -> None:
    narrative = sys.argv[1] if len(sys.argv) > 1 else SAMPLE
    orchestrator = Orchestrator()

    print("Claro — mode: {} | knowledge: {}\n".format(
        orchestrator.mode, orchestrator.store.name))
    print("Narrative:\n  {}\n".format(narrative))

    analysis = orchestrator.analyze(narrative)

    print("── Extracted facts (confirm before planning) " + "─" * 20)
    for name, fact in analysis.profile.facts.items():
        print("  {:<24} = {:<12} ({})".format(
            name, str(fact.value), fact.source_quote[:40] or "—"))

    print("\n── Provisional verdicts " + "─" * 40)
    for verdict in analysis.verdicts:
        print("  {} {:<28} {}".format(
            STATUS_ICON[verdict.status], verdict.program_name, verdict.status))
        for criterion in verdict.criteria:
            mark = {"met": "✓", "not_met": "✗", "unknown": "?"}[criterion.status]
            cite = criterion.citation.section if criterion.citation else "—"
            print("      {} {} [{}]".format(mark, criterion.label, cite))

    print("\n── Verification: {} ({} checks, {} pass(es)) ".format(
        "PASSED" if analysis.verification.passed else "FAILED",
        analysis.verification.checks_run,
        analysis.verification.iterations,
    ))

    # Simulate the human confirmation step (no corrections).
    response = orchestrator.plan(analysis.case_id, {})

    print("\n── Action plan " + "─" * 48)
    for step in response.plan.steps:
        print("  {}. {}".format(step.order, step.title))
        print("       {}".format(step.detail[:100]))
    print("\n  Documents to gather:")
    for document in response.plan.documents:
        print("    • {}".format(document))

    print("\n── Reasoning trace " + "─" * 44)
    for event in analysis.trace + response.trace:
        print("  [{:>6.1f} ms] {:<12} {:<24} {}".format(
            event.duration_ms, event.agent, event.step, event.detail[:60]))

    print("\n{}".format(response.plan.disclaimer))


if __name__ == "__main__":
    main()
