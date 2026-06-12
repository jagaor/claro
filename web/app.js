/* Claro front-end — vanilla JS, no build step, fully keyboard accessible. */
"use strict";

// ── Sample personas ──────────────────────────────────────────────────
const SAMPLES = {
  ana: "I'm a single mother with two kids. I lost my job last month. We rent a small flat and my income is about €950 a month now. I am 34 and have lived here for 10 years.",
  luis: "I'm 41 and I have a disability degree of 45%. I work part-time and earn around €1,100 per month. I rent a room and have lived here for 6 years.",
  maria: "I care for my mother who needs help all day, so I can't work full time. My husband works and we have one child. Our household income is €1,700 a month and we have lived here for 20 years.",
};

// Mirror of the backend fact schema, for the confirmation form.
const FACT_FIELDS = [
  { key: "monthly_income_eur", label: "Monthly household income (€)", type: "number" },
  { key: "household_size", label: "People in your household", type: "number" },
  { key: "age", label: "Your age", type: "number" },
  { key: "children_count", label: "Dependent children", type: "number" },
  { key: "housing_status", label: "Your housing", type: "select",
    options: ["", "renting", "owner", "with_family", "homeless"] },
  { key: "employment_status", label: "Your work situation", type: "select",
    options: ["", "employed", "unemployed", "self_employed", "retired", "student"] },
  { key: "disability_status", label: "Recognized disability?", type: "bool" },
  { key: "disability_degree_pct", label: "Disability degree (%)", type: "number" },
  { key: "is_carer", label: "Do you care for a dependent person?", type: "bool" },
  { key: "residency_years", label: "Years living in the area", type: "number" },
  { key: "savings_eur", label: "Household savings (€)", type: "number" },
];

const STATUS_TEXT = {
  likely_eligible: "✅ Likely eligible",
  not_eligible: "❌ Not eligible",
  needs_info: "❓ We need more info",
};

const $ = (id) => document.getElementById(id);
let caseId = null;
let lastAnalysis = null;
let easyRead = false;

// ── Accessibility toolbar ────────────────────────────────────────────
let fontScale = 1;
$("font-up").addEventListener("click", () => setFontScale(fontScale + 0.1));
$("font-down").addEventListener("click", () => setFontScale(fontScale - 0.1));
function setFontScale(value) {
  fontScale = Math.min(1.6, Math.max(0.8, value));
  document.documentElement.style.setProperty("--font-scale", fontScale.toFixed(2));
}

function bindToggle(buttonId, apply) {
  const button = $(buttonId);
  button.addEventListener("click", () => {
    const pressed = button.getAttribute("aria-pressed") !== "true";
    button.setAttribute("aria-pressed", String(pressed));
    apply(pressed);
  });
}
bindToggle("contrast-toggle", (on) => document.documentElement.classList.toggle("high-contrast", on));
bindToggle("dyslexia-toggle", (on) => document.documentElement.classList.toggle("dyslexia-friendly", on));
bindToggle("easyread-toggle", (on) => { easyRead = on; rerenderNarratives(); });

// ── Samples ──────────────────────────────────────────────────────────
document.querySelectorAll(".sample-btn").forEach((button) => {
  button.addEventListener("click", () => {
    $("narrative").value = SAMPLES[button.dataset.sample];
    $("narrative").focus();
  });
});

// ── Phase 1: analyze ─────────────────────────────────────────────────
$("narrative-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const narrative = $("narrative").value.trim();
  setStatus("The agents are reading your situation…");
  $("analyze-btn").disabled = true;
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ narrative }),
    });
    if (!response.ok) {
      const err = await response.json();
      throw new Error(err.detail && err.detail.message ? err.detail.message : "Something went wrong.");
    }
    lastAnalysis = await response.json();
    caseId = lastAnalysis.case_id;
    setStatus("");
    renderFactsForm(lastAnalysis.profile);
    renderVerdicts(lastAnalysis.verdicts, lastAnalysis.verification, true);
    renderTrace(lastAnalysis.trace);
    show("confirm-section");
    show("verdicts-section");
    show("trace-section");
    hide("plan-section");
    $("confirm-heading").focus({ preventScroll: false });
    $("confirm-section").scrollIntoView();
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    $("analyze-btn").disabled = false;
  }
});

// ── Phase 2: human confirmation → plan ───────────────────────────────
$("facts-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const corrected = collectFacts();
  setStatus("Re-checking every rule with your confirmed facts…");
  $("confirm-btn").disabled = true;
  try {
    const response = await fetch("/api/plan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ case_id: caseId, corrected_facts: corrected }),
    });
    if (!response.ok) throw new Error("Could not build the plan. Please try again.");
    const result = await response.json();
    setStatus("");
    renderVerdicts(result.verdicts, result.verification, false);
    renderPlan(result.plan);
    renderTrace(lastAnalysis.trace.concat(result.trace));
    show("plan-section");
    $("plan-heading").focus();
    $("plan-section").scrollIntoView();
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    $("confirm-btn").disabled = false;
  }
});

$("print-btn").addEventListener("click", () => window.print());

// ── Renderers ────────────────────────────────────────────────────────
function renderFactsForm(profile) {
  const grid = $("facts-grid");
  grid.textContent = "";
  FACT_FIELDS.forEach((field) => {
    const known = profile.facts[field.key];
    const wrapper = document.createElement("div");
    wrapper.className = "fact-field" + (known ? " extracted" : "");

    const label = document.createElement("label");
    label.setAttribute("for", "fact-" + field.key);
    label.textContent = field.label;
    wrapper.appendChild(label);

    let input;
    if (field.type === "select" || field.type === "bool") {
      input = document.createElement("select");
      const options = field.type === "bool" ? ["", "yes", "no"] : field.options;
      options.forEach((option) => {
        const element = document.createElement("option");
        element.value = option;
        element.textContent = option === "" ? "— not sure —" : option.replace(/_/g, " ");
        input.appendChild(element);
      });
      if (known) {
        input.value = field.type === "bool" ? (known.value ? "yes" : "no") : String(known.value);
      }
    } else {
      input = document.createElement("input");
      input.type = "number";
      input.step = "any";
      input.min = "0";
      if (known) input.value = known.value;
    }
    input.id = "fact-" + field.key;
    input.dataset.key = field.key;
    input.dataset.type = field.type;
    wrapper.appendChild(input);

    if (known && known.source_quote) {
      const quote = document.createElement("span");
      quote.className = "source-quote";
      quote.textContent = 'From your words: "' + known.source_quote + '"';
      wrapper.appendChild(quote);
    }
    grid.appendChild(wrapper);
  });
}

function collectFacts() {
  const corrected = {};
  document.querySelectorAll("#facts-grid [data-key]").forEach((input) => {
    const value = input.value;
    if (value === "" || value === null) return;
    if (input.dataset.type === "bool") corrected[input.dataset.key] = value === "yes";
    else if (input.dataset.type === "number") corrected[input.dataset.key] = Number(value);
    else corrected[input.dataset.key] = value;
  });
  return corrected;
}

function renderVerdicts(verdicts, verification, provisional) {
  const summary = $("verification-summary");
  summary.textContent =
    (verification.passed ? "🛡️ Verifier audit: PASSED — " : "⚠️ Verifier audit: issues found — ") +
    verification.checks_run + " checks across grounding, status logic, " +
    "number consistency and profile sanity (" + verification.iterations + " pass" +
    (verification.iterations > 1 ? "es" : "") + ")." +
    (provisional ? " These verdicts are provisional until you confirm your facts." : "");

  const container = $("verdicts");
  container.textContent = "";
  verdicts.forEach((verdict) => {
    const card = document.createElement("article");
    card.className = "verdict-card " + verdict.status;
    card.setAttribute("aria-label", verdict.program_name + ": " + STATUS_TEXT[verdict.status]);

    const head = document.createElement("div");
    head.className = "verdict-head";
    const title = document.createElement("h3");
    title.className = "verdict-title";
    title.textContent = verdict.program_name;
    const badge = document.createElement("span");
    badge.className = "badge " + verdict.status;
    badge.textContent = STATUS_TEXT[verdict.status];
    head.appendChild(title);
    head.appendChild(badge);
    card.appendChild(head);

    const benefit = document.createElement("p");
    benefit.className = "benefit-line";
    benefit.textContent = verdict.benefit;
    card.appendChild(benefit);

    const narrative = document.createElement("p");
    narrative.className = "verdict-narrative";
    narrative.dataset.normal = verdict.narrative;
    narrative.dataset.easy = verdict.easy_read;
    narrative.textContent = easyRead ? verdict.easy_read : verdict.narrative;
    card.appendChild(narrative);

    const list = document.createElement("ul");
    list.className = "criteria";
    verdict.criteria.forEach((criterion, index) => {
      const item = document.createElement("li");
      const mark = document.createElement("span");
      mark.className = "crit-mark " + criterion.status;
      mark.textContent = criterion.status === "met" ? "✓" : criterion.status === "not_met" ? "✗" : "?";
      mark.setAttribute("aria-label", criterion.status.replace("_", " "));
      item.appendChild(mark);

      const body = document.createElement("div");
      body.appendChild(document.createTextNode(criterion.label + " — your answer: " + criterion.actual + ". "));

      if (criterion.citation) {
        const quoteId = "quote-" + verdict.program_id + "-" + index;
        const citeButton = document.createElement("button");
        citeButton.type = "button";
        citeButton.className = "cite-btn";
        citeButton.textContent = "source " + criterion.citation.section;
        citeButton.setAttribute("aria-expanded", "false");
        citeButton.setAttribute("aria-controls", quoteId);
        const quote = document.createElement("span");
        quote.className = "cite-quote hiddenquote";
        quote.id = quoteId;
        quote.textContent = '"' + criterion.citation.quote + '" — ' + criterion.citation.source;
        citeButton.addEventListener("click", () => {
          const isHidden = quote.classList.toggle("hiddenquote");
          citeButton.setAttribute("aria-expanded", String(!isHidden));
        });
        body.appendChild(citeButton);
        body.appendChild(quote);
      }
      item.appendChild(body);
      list.appendChild(item);
    });
    card.appendChild(list);
    container.appendChild(card);
  });
}

function renderPlan(plan) {
  const steps = $("plan-steps");
  steps.textContent = "";
  plan.steps.forEach((step) => {
    const item = document.createElement("li");
    const title = document.createElement("span");
    title.className = "step-title";
    title.textContent = step.title;
    const detail = document.createElement("span");
    detail.dataset.normal = step.detail;
    detail.dataset.easy = step.easy_read;
    detail.textContent = easyRead ? step.easy_read : step.detail;
    item.appendChild(title);
    item.appendChild(detail);
    steps.appendChild(item);
  });

  fillList("plan-docs", plan.documents, "No extra documents needed.");
  fillList("plan-deadlines", plan.deadlines, "No urgent deadlines.");
  $("plan-disclaimer").textContent = plan.disclaimer;
}

function fillList(id, items, emptyText) {
  const list = $(id);
  list.textContent = "";
  (items.length ? items : [emptyText]).forEach((text) => {
    const item = document.createElement("li");
    item.textContent = text;
    list.appendChild(item);
  });
}

function renderTrace(events) {
  const list = $("trace-list");
  list.textContent = "";
  events.forEach((event) => {
    const item = document.createElement("li");
    const agent = document.createElement("span");
    agent.className = "trace-agent";
    agent.textContent = event.agent;
    const ms = document.createElement("span");
    ms.className = "trace-ms";
    ms.textContent = " " + event.duration_ms.toFixed(1) + " ms — ";
    item.appendChild(agent);
    item.appendChild(document.createTextNode(" · " + event.step));
    item.appendChild(ms);
    item.appendChild(document.createTextNode(event.detail));
    list.appendChild(item);
  });
}

function rerenderNarratives() {
  document.querySelectorAll("[data-normal]").forEach((element) => {
    element.textContent = easyRead ? element.dataset.easy : element.dataset.normal;
  });
}

// ── Helpers ──────────────────────────────────────────────────────────
function setStatus(message, isError) {
  const status = $("status");
  status.textContent = message;
  status.className = isError ? "error" : "";
}
function show(id) { $(id).classList.remove("hidden"); }
function hide(id) { $(id).classList.add("hidden"); }

// Make section headings focusable for focus management.
["confirm-heading", "plan-heading"].forEach((id) => $(id).setAttribute("tabindex", "-1"));
