<div align="center">

# Claro

### Benefits, made clear.

**An accessibility-first multi-agent reasoning system that turns dense public-benefit
rules into verified, cited, plain-language action plans — for the people who need
them most and understand them least.**

*Microsoft Agents League @ AI Skills Fest · 🧠 Reasoning Agents track ·
Microsoft Foundry + Foundry IQ*

[Quick start](#-quick-start-3-commands-no-cloud-needed) ·
[Architecture](#-architecture) ·
[Reasoning design](#-how-the-reasoning-works) ·
[Safety](#-reliability--safety) ·
[Accessibility](#-accessibility) ·
[Evals](#-evaluation)

</div>

---

## 💡 The problem

Billions of euros in social benefits go unclaimed every year — not because people
aren't entitled, but because the rules are written in language they can't penetrate.
The people most likely to qualify (low literacy, cognitive disabilities, recent
migrants, elderly, people in crisis) are exactly the people least equipped to parse
eligibility clauses, income ceilings, and disqualifiers across a dozen programs.

A wrong answer here isn't an inconvenience. Telling a family they qualify for help
that later gets denied — or worse, missing help they were entitled to — has real
human cost. **This is a domain where an AI system must not guess.**

## ✨ What Claro does

You describe your situation in your own words. Five specialized agents then:

1. **extract** the facts (keeping the exact words each fact came from),
2. **retrieve** the published program rules through **Foundry IQ** (grounded, citable),
3. **evaluate** every eligibility criterion with a **deterministic rule engine** —
   met ✓ / not met ✗ / unknown ? — never guessing missing information,
4. **verify** the whole result with a critic agent that audits grounding, logic,
   and even hunts for hallucinated numbers in the prose,
5. **pause** for you to confirm what was understood (human-in-the-loop), and only then
6. **plan**: which programs to apply for, in what order, with which documents,
   before which deadlines — every claim linked to the exact section (§2.1…) of the
   source text, in standard or easy-read language.

### The design principle that runs through everything

> **LLMs extract and explain. Code computes.**
> No eligibility verdict, comparison, or sum is ever delegated to a language model —
> not even the legal income ceilings that depend on the IPREM index and household
> size; those are computed deterministically. The model's prose is then audited
> *against the computed evidence* by a verifier agent before a person ever sees it.

## 🚀 Quick start (3 commands, no cloud needed)

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
uvicorn server:app --port 8000
# open http://127.0.0.1:8000 and click one of the sample cases
```

Runs fully offline in deterministic `mock` mode — same pipeline, same rule engine,
same verifier, with a local emulator implementing the Foundry IQ retrieval contract.
To run live against **Microsoft Foundry + Foundry IQ**, see
[docs/AZURE_FOUNDRY_SETUP.md](docs/AZURE_FOUNDRY_SETUP.md) (≈15 minutes):

```bash
cp .env.example .env        # add your Foundry endpoint + key, set CLARO_MODE=foundry
python scripts/seed_foundry_iq.py   # seed the knowledge base (Azure AI Search)
uvicorn server:app --port 8000
```

Prefer the terminal? `python scripts/demo_cli.py` runs a full case end-to-end and
prints the verdicts, the plan, and the complete reasoning trace.

## 🏗 Architecture

![Claro architecture: five agents orchestrated around a deterministic rule engine, with Microsoft Foundry for language and Foundry IQ for grounded knowledge retrieval](docs/images/architecture.svg)

| Agent | Role | LLM use (live mode) | Deterministic core (always) |
|---|---|---|---|
| **Intake** | narrative → structured facts | JSON-schema extraction | pattern extractor backstop; closed fact schema |
| **Knowledge** | ground the case in program rules | — | **Foundry IQ** retrieval; injection-sanitized passages |
| **Reasoner** | criterion-by-criterion verdicts | polishes explanations | three-valued rule engine computes every verdict |
| **Verifier** | audit before anything ships | reflection rewrites | grounding, status-logic, hallucinated-number, sanity checks |
| **Planner** | verified verdicts → action plan | softens step prose | step ordering, document dedup, deadlines, citations |

**Microsoft IQ integration (required this edition):** the Knowledge Agent retrieves
through a **Foundry IQ knowledge base** (agentic retrieval on Azure AI Search) — the
corpus is chunked by section anchor so every retrieved passage is independently
citable. The same contract is implemented by a local emulator
([src/claro/knowledge/local_store.py](src/claro/knowledge/local_store.py)) so the
whole system runs offline: in demos, in CI, and in the eval suite. On any live
retrieval failure, the pipeline degrades to the emulator and **records the fallback
in the trace** instead of dying.

## 🧠 How the reasoning works

Every program document carries a machine-readable rule tree that mirrors its
human-readable text, citing the section anchors that justify each criterion:

```yaml
# Ingreso Mínimo Vital (real, España estatal):
eligibility:
  all_of:
    - any_of:                                  # two ways to be the holder
        - { fact: age, op: gte, value: 23, cite: "§2.1" }
        - { fact: children_count, op: gte, value: 1, cite: "§2.1" }
    - fact: monthly_income_eur                 # ceiling is COMPUTED, not literal:
      op: lt                                   # 658,81 €/mes × household factor,
      value_fact: imv_renta_garantizada_eur    # derived in legal.py from IPREM
      cite: "§2.2"
    - { fact: residency_years, op: gte, value: 1, cite: "§2.3" }
```

The engine evaluates with **three-valued logic**: a fact the user never mentioned is
`unknown`, not assumed — so an undecided program comes back as *"we need more info"*
with the exact missing facts and the documents that would prove them. `value_fact`
references a threshold computed deterministically from the household (here, the IMV
guaranteed income for the user's number of members). The human-confirmation step
closes the loop: correct a fact and every verdict is recomputed, re-verified,
re-cited.

The full reasoning trace (every agent step, with real durations) is returned by the
API and rendered in the UI under *"How the agents reasoned"*.

## 🌍 Real benefits, by country & region — multilingual by design

Benefit rules are location-specific and the people who need them often don't speak
the official language comfortably — so **country → region** selection and language
are first-class:

- **Real Spanish benefits.** The flagship jurisdiction is **Spain · Andalusia**,
  with six real programs transcribed from official 2025 sources, each citing its
  origin (BOE, IMSERSO, MITECO, Seguridad Social, Junta de Andalucía):
  Ingreso Mínimo Vital, Bono Social Eléctrico, Bono Social Térmico, Pensión No
  Contributiva de Invalidez (state) + Renta Mínima de Inserción Social en Andalucía
  and the Prestación por Cuidados en el Entorno Familiar (regional).
- **State + regional entitlements stack.** Choosing *Spain · Andalusia* evaluates
  national **and** Andalusian programs together, exactly as entitlements really
  accumulate. The UI advertises more regions (Madrid, Cataluña, C. Valenciana) as
  *coming soon* — each is just another corpus to load.
- **Computed legal thresholds, never guessed.** Several Spanish benefits have no
  fixed income ceiling — it's *computed* from the IPREM index and household
  composition (IMV guaranteed income, electricity-bonus ceiling). Claro computes
  these deterministically in [`src/claro/legal.py`](src/claro/legal.py) and the rule
  trees reference them; if the inputs are unknown the threshold is absent and the
  verdict is honestly "needs more info".
- **Scoping is safety.** Retrieval and reasoning are always scoped to the user's
  jurisdiction — another country's rules are never mixed in.
- **Languages.** The UI, every agent-generated narrative, easy-read text, plan
  step, and guardrail refusal exist in **English and Spanish**
  ([`src/claro/i18n.py`](src/claro/i18n.py)); offline fact extraction understands
  both, and in live mode the Foundry model extracts from any language into the
  same canonical fact schema. An English demo jurisdiction (*Alderbrook*,
  fictional) shows the engine is content-agnostic.
- **Adapting to a new region** = drop its corpus (rules + machine-readable rule
  trees, citing official sources) into a directory, register the jurisdiction,
  seed its knowledge base. The engine doesn't change.

> ⚠️ The Spanish figures are real and sourced (2025), reproduced for a hackathon
> demo. A real deployment must re-verify every threshold against the BOE and have
> the issuing agency review the rule trees — which is exactly why Claro cites a
> source on every single criterion.

## 🛡 Reliability & safety

- **Deterministic verdicts** — eligibility is computed by code, so the same case
  always produces the same answer. The eval suite enforces this in CI.
- **Verifier agent** — audits every result: each criterion must cite a real source
  passage; verdict statuses must be derivable from leaf results; **any number in a
  narrative that doesn't exist in the underlying evidence is flagged as a
  hallucination** and the narrative is regenerated (bounded reflection loop).
- **PII redaction before anything else** — emails, phones, national IDs, IBANs and
  card numbers are stripped from the narrative before it reaches any model, log, or
  trace ([src/claro/safety/redaction.py](src/claro/safety/redaction.py)).
- **Guardrails** — prompt-injection and out-of-scope screening on input; retrieved
  knowledge passages are sanitized before entering any LLM prompt (indirect
  injection mitigation).
- **Human-in-the-loop by design** — no plan exists until the person confirms the
  extracted facts. Corrections are first-class, not an afterthought.
- **Graceful degradation** — every agent has a deterministic fallback; a Foundry
  outage degrades quality of prose, never correctness of verdicts.
- **Transparency** — the UI states it's an AI system, that output is guidance (not
  a decision), and shows its work: facts with source quotes, criteria with section
  citations, and the full agent trace.

See [docs/RESPONSIBLE_AI.md](docs/RESPONSIBLE_AI.md) for the complete write-up.

## ♿ Accessibility

Accessibility is the product, not a feature — the whole point is making opaque
systems navigable for everyone:

- WCAG 2.2 AA color contrast in every theme; visible focus everywhere
- **Bilingual end to end** (English/Spanish): UI, agent narratives, easy-read
  text, plans, and even guardrail refusals — language is an access need too
- **Easy-read mode**: every verdict and plan step has a parallel easy-read version
- High-contrast theme, adjustable text size, dyslexia-friendly spacing toggle
- Full keyboard operability, skip links, `aria-live` status, focus management
- Status conveyed by icon + text + color (never color alone)
- `prefers-reduced-motion` respected; 44px+ touch targets; printable plan

Details and screen-reader walkthrough: [docs/ACCESSIBILITY.md](docs/ACCESSIBILITY.md).

## 🧪 Evaluation

```
metric                    score  threshold   status
fact_accuracy           100.0%       90%      PASS
verdict_accuracy        100.0%       95%      PASS
citation_coverage       100.0%      100%      PASS
guardrail_pass_rate     100.0%      100%      PASS
```

Golden cases cover real Spanish cases in Spain·Andalusia (single mother, disability,
retiree), the English demo jurisdiction, all-unknown profiles, and hostile inputs in
both languages (`python evals/run_evals.py`, also run in CI together with 38 unit and
integration tests — including the computed-threshold maths). The same suite can be pointed at the live Foundry system —
same cases, same thresholds. See [docs/EVALUATION.md](docs/EVALUATION.md).

## 📁 Repository tour

```
server.py                  FastAPI app (2-phase API: /api/analyze → /api/plan)
src/claro/
  orchestrator.py          the workflow wiring all five agents + human gate
  rules.py                 deterministic three-valued rule engine
  agents/                  intake · knowledge · reasoner · verifier · planner
  knowledge/               Foundry IQ client + same-contract local emulator
  safety/                  PII redaction · guardrails · retrieval sanitizer
  legal.py                 deterministic computation of legal thresholds (IPREM…)
  i18n.py                  locale catalogs for all agent-generated text (en/es)
  telemetry.py             per-step tracing (OpenTelemetry-compatible)
web/                       accessible bilingual UI (vanilla JS, no build step)
data/knowledge/            corpora: es-estatal · es-andalucia (real) · alderbrook (demo)
evals/                     golden-case evaluation harness (ES real + EN demo)
tests/                     38 unit + integration tests
scripts/                   demo CLI · Foundry IQ seeding
docs/                      setup · architecture · a11y · RAI · demo script
```

## 🎬 Demo video

▶️ **[Watch the 5-minute demo](https://example.com/REPLACE-WITH-YOUR-VIDEO-LINK)** *(YouTube)*

## 🏆 Built for Agents League

| Judging criterion | Where to look |
|---|---|
| Accuracy & Relevance | real, sourced Spanish benefits (2025); deterministic verdicts; 100% eval scores; Foundry + Foundry IQ |
| Reasoning & Multi-step Thinking | 5-agent decomposition, rule trees, **computed legal thresholds (IPREM × household)**, reflection loop, visible trace |
| Creativity & Originality | "LLMs explain, code computes" inversion; benefit non-take-up as a reasoning domain; state+regional stacking |
| User Experience & Presentation | accessible UI, easy-read mode, citation popovers, printable plan |
| Reliability & Safety | verifier agent, hallucinated-number detector, PII redaction, guardrails, HITL |

**Transparency note:** built with AI-assisted development (GitHub Copilot–style
agentic coding), which this contest explicitly encourages. The demo corpus is
fictional; a real deployment would load the issuing agency's authoritative corpus
into Foundry IQ — the architecture is unchanged.

## ⚖️ Disclaimer & license

Claro provides guidance, not decisions — final eligibility always rests with the
issuing agency. Sample data only; no real benefits information. MIT License.
