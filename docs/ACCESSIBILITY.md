# Accessibility in Claro

Claro exists because dense bureaucratic language excludes people. An
inaccessible interface would defeat its own purpose, so accessibility
decisions came first, not last.

## Who we designed for

- People with **low literacy** or for whom the official language is not
  their first language → plain-language output (B1), **easy-read mode**
  with short sentences and one idea per line, and a **fully bilingual
  experience (EN/ES)** — every agent output is generated in the user's
  language, not machine-translated after the fact.
- People with **cognitive disabilities** → one question at a time, explicit
  step numbers, no time limits, consistent layout, confirmation before
  anything happens.
- **Screen reader users** → semantic landmarks/headings, labeled controls,
  `aria-live` status updates, `aria-expanded` on citation popovers, focus
  moved to each new step's heading.
- **Low vision** → WCAG 2.2 AA contrast in both themes, high-contrast
  toggle, text scaling (80–160%) that reflows without loss.
- People with **dyslexia** → spacing toggle (letter/word spacing,
  line-height 2, max 60ch measure).
- **Motor impairments** → everything keyboard-operable, visible focus,
  44px+ targets, skip link.
- **Vestibular sensitivity** → `prefers-reduced-motion` kills all animation
  (none is essential).

## Specific implementation notes

| Concern | Implementation |
|---|---|
| Status meaning | icon ✓/✗/? + text + color — never color alone |
| Verdict badges | full text ("Likely eligible"), not abbreviations |
| Citations | `<button aria-expanded>` toggling an inline quoted passage |
| Forms | every input has a visible `<label>`; extracted facts show their source quote as context |
| Focus management | after analyze → focus moves to "Did we understand you correctly?"; after plan → to the plan heading |
| Live updates | single polite `role="status"` region; no competing announcements |
| Print | the plan prints clean (interface chrome hidden) for people who prefer paper or need to bring it to an office |

## Easy-read mode

Every verdict narrative and every plan step is generated in **two parallel
versions** by the backend (`narrative`/`easy_read`, `detail`/`easy_read`) —
easy-read is a first-class output of the agents, not a client-side
simplification. The toggle swaps all of them at once.

## Testing performed

- Full keyboard pass (no mouse) through both phases of the flow.
- Automated checks: labels, contrast pairs, heading order, focus visibility.
- macOS VoiceOver smoke pass over the analyze → confirm → plan flow.

## Known gaps (honest list)

- The dyslexia toggle uses spacing adjustments; bundling a specialized font
  (e.g. Atkinson Hyperlegible files) would strengthen it.
- The product is fully bilingual (English/Spanish) — UI, agent narratives,
  plans and refusals; additional languages need a locale catalog plus
  extraction patterns (offline) and eval cases.
- No voice input yet — planned, as typing is itself a barrier for some users.
