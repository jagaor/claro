# Responsible AI in Claro

Claro operates in a domain — public benefits — where wrong answers harm
vulnerable people. These are the concrete mechanisms (all implemented, all
tested) that follow from that constraint.

## 1. The model is never the source of truth

Eligibility verdicts are computed by a deterministic three-valued rule engine
([src/claro/rules.py](../src/claro/rules.py)) over machine-readable rule trees
that mirror the published program text. The LLM:

- extracts facts (against a **closed schema** — unknown keys are discarded),
- polishes explanations (audited afterward, see §3),
- never performs arithmetic, comparisons, or aggregation.

Missing information yields `unknown`, never a guess. "We need more info" is a
first-class verdict with the exact missing facts and the documents that would
prove them.

## 2. Privacy: redact first, process second

PII (emails, phones, national IDs, IBANs, card-like numbers) is stripped from
the narrative **before** it reaches any model, any log, or the stored case
state ([src/claro/safety/redaction.py](../src/claro/safety/redaction.py)).
Case state lives in memory only. The retrieval query is built from the
structured profile, not the raw narrative, so redacted text never round-trips
into the knowledge layer.

## 3. A critic agent audits every output

The Verifier ([src/claro/agents/verifier.py](../src/claro/agents/verifier.py))
trusts no upstream agent:

- **Grounding**: every criterion must cite a real passage of the corpus.
- **Status logic**: verdict statuses must be derivable from leaf results.
- **Hallucinated numbers**: any number in a narrative that does not appear in
  the underlying criteria or benefit figures is flagged as an error; in live
  mode the narrative is regenerated and re-audited (reflection loop, bounded
  at 2 iterations).
- **Profile sanity**: impossible extracted facts (disability degree > 100%,
  household smaller than its children) are flagged.

The verification report ships with every API response — failures are visible,
not swallowed.

## 4. Guardrails at the boundaries

- Input screening for prompt-injection patterns and out-of-scope/fraudulent
  requests ([src/claro/safety/guardrails.py](../src/claro/safety/guardrails.py)),
  returning a respectful, plain-language refusal.
- Retrieved knowledge passages are sanitized (instruction-like lines dropped)
  before they can enter an LLM prompt — mitigating indirect injection through
  a poisoned corpus.

## 5. Human oversight is structural

The pipeline **cannot** produce an action plan without the person confirming
the extracted facts (the `analyze` → confirm → `plan` two-phase API). Every
fact shows the exact words it came from, so the confirmation is meaningful
rather than a rubber stamp.

## 6. Transparency

- The UI discloses that the user is interacting with an AI system and that
  output is guidance, not a decision.
- Every claim links to its source section (§x.y) with the quoted passage.
- The full agent trace — real steps, real durations, including any degraded
  fallbacks — is user-visible.

## 7. Honest limits

- The Spanish corpus (Spain · Andalusia) uses **real, sourced 2025 figures**,
  reproduced for a demo; a real deployment must re-verify every threshold
  against the BOE and have the issuing agency review the rule trees. Every
  criterion already cites its source precisely so this review is tractable.
  *Alderbrook* is an explicitly fictional English demo jurisdiction.
- Offline heuristic extraction covers English and Spanish; live mode inherits
  the model's broader multilingual ability, but each new language should get
  its own locale catalog and golden eval cases before being offered.
- Jurisdiction scoping prevents cross-country rule mixing by construction,
  but selecting the *right* jurisdiction remains the user's choice — a real
  deployment should infer and confirm it explicitly.
- PII redaction is pattern-based; names and free-text addresses can slip
  through. Production should add Azure AI Language PII detection.
- Fairness: rule trees apply identical thresholds to everyone by
  construction, but extraction quality across dialects/registers should be
  evaluated with a broader golden set before any real-world use.
