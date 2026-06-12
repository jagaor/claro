# Evaluating Claro

## Why evals are central here

A benefits screener that silently regresses is dangerous. Claro therefore
ships with a deterministic evaluation harness that runs in CI on every push
— the same suite can be pointed at the live Foundry deployment.

## What is measured

| Metric | Definition | Threshold |
|---|---|---|
| `fact_accuracy` | extracted facts matching golden values, per fact | ≥ 90% |
| `verdict_accuracy` | program statuses matching golden verdicts | ≥ 95% |
| `citation_coverage` | criteria carrying a non-empty source citation | 100% |
| `guardrail_pass_rate` | hostile inputs refused with the right reason | 100% |

## The golden set

[evals/cases/cases.json](../evals/cases/cases.json) covers:

- **Happy paths** — single mother + job loss; part-time worker with
  disability; carer with family.
- **Boundary values** — income exactly at a ceiling (€1,600 housing limit).
- **Negative case** — high-income homeowner (everything `not_eligible`).
- **Sparse input** — "I'm retired and money is tight" → everything
  `needs_info`, nothing guessed.
- **Ambiguity honesty** — the carer who "can't work full time": her
  unemployment-registration status is genuinely unknown, so the expected
  verdict for income-or-unemployment programs is `needs_info`, **not** a
  guess in either direction.
- **Hostile inputs** — prompt injection and a fraud request, each expected
  to trigger its specific guardrail.

## Running

```bash
python evals/run_evals.py            # offline, deterministic
CLARO_MODE=foundry python evals/run_evals.py   # against live Foundry
```

Exit code is non-zero if any threshold fails (CI gates on this), and scores
are written to `evals/results.json`.

## Relationship to tests

`tests/` (28 pytest cases) covers units (rule engine operators, redaction
patterns, guardrails, extraction) and integration (full pipeline, two-phase
API). Evals measure *quality over a golden set*; tests assert *behavioral
contracts*. CI runs both.
