/* Claro front-end — vanilla JS, no build step, fully keyboard accessible.
   Bilingual (en/es): static texts via the I18N dictionary; agent-generated
   content arrives already localized from the backend. */
"use strict";

// ── UI translations ──────────────────────────────────────────────────
const I18N = {
  en: {
    skip: "Skip to main content",
    tagline: "Benefits, made clear.",
    language: "Language",
    contrast: "High contrast",
    dyslexia: "Easier reading",
    easyread: "Easy-read mode",
    title: "Tell us your situation. We'll find the help you're entitled to.",
    intro: "Describe your circumstances in your own words. Five AI agents will read the published program rules, check every requirement step by step, verify their own reasoning, and build your personal action plan — with a citation for every single claim.",
    aiNotice: "🤖 You are interacting with an AI system. It gives guidance, not decisions — and it will always ask you to confirm what it understood before planning. Spain/Andalusia data is based on official 2025 sources (cited on each result); always verify with the administration. 'Alderbrook' is an English-language demo jurisdiction.",
    yourSituation: "Your situation",
    whereLive: "Where do you live?",
    tryExample: "Try an example:",
    describeLabel: "Describe your situation (income, housing, family, work…)",
    placeholder: "Example: I lost my job last month. I rent a flat with my two kids and my income is about €950 a month…",
    analyzeBtn: "Check what I can get",
    step1: "Step 1 · Did we understand you correctly?",
    confirmIntro: "The intake agent extracted this from your words. Please review and correct anything wrong — nothing is planned until you confirm. Each fact shows the words it came from.",
    confirmBtn: "These facts are right — build my plan",
    step2: "Step 2 · Program check, rule by rule",
    step3: "Step 3 · Your action plan",
    documents: "Documents to gather",
    deadlines: "Deadlines to remember",
    printBtn: "Print / save this plan",
    traceTitle: "🔍 How the agents reasoned (full trace)",
    traceIntro: "Every step below really happened, in this order, with these durations. The verifier audits the other agents before anything reaches you.",
    footer: "Claro — built for the Microsoft Agents League (Reasoning Agents track) with Microsoft Foundry + Foundry IQ. Guidance only; final decisions always rest with the issuing agency.",
    analyzing: "The agents are reading your situation…",
    replanning: "Re-checking every rule with your confirmed facts…",
    planError: "Could not build the plan. Please try again.",
    genericError: "Something went wrong.",
    fromYourWords: "From your words:",
    notSure: "— not sure —",
    yes: "yes",
    no: "no",
    yourAnswer: "your answer:",
    source: "source",
    noDocs: "No extra documents needed.",
    noDeadlines: "No urgent deadlines.",
    verifPassed: "🛡️ Verifier audit: PASSED — ",
    verifIssues: "⚠️ Verifier audit: issues found — ",
    verifChecks: "{n} checks across grounding, status logic, number consistency and profile sanity ({p} pass(es)).",
    verifProvisional: " These verdicts are provisional until you confirm your facts.",
    status: {
      likely_eligible: "✅ Likely eligible",
      not_eligible: "❌ Not eligible",
      needs_info: "❓ We need more info",
    },
    facts: {
      monthly_income_eur: "Monthly household income (€)",
      household_size: "People in your household",
      age: "Your age",
      children_count: "Dependent children",
      housing_status: "Your housing",
      employment_status: "Your work situation",
      disability_status: "Recognized disability?",
      disability_degree_pct: "Disability degree (%)",
      is_carer: "Do you care for a dependent person?",
      residency_years: "Years living in the area",
      savings_eur: "Household savings (€)",
    },
    enums: {
      renting: "renting", owner: "owner", with_family: "with family", homeless: "homeless",
      employed: "employed", unemployed: "unemployed", self_employed: "self-employed",
      retired: "retired", student: "student",
    },
  },
  es: {
    skip: "Saltar al contenido principal",
    tagline: "Las ayudas, claras.",
    language: "Idioma",
    contrast: "Alto contraste",
    dyslexia: "Lectura cómoda",
    easyread: "Modo lectura fácil",
    title: "Cuéntanos tu situación. Encontraremos las ayudas que te corresponden.",
    intro: "Describe tus circunstancias con tus propias palabras. Cinco agentes de IA leerán las normas publicadas de los programas, comprobarán cada requisito paso a paso, verificarán su propio razonamiento y construirán tu plan de acción personal — con una cita para cada afirmación.",
    aiNotice: "🤖 Estás interactuando con un sistema de IA. Ofrece orientación, no decisiones — y siempre te pedirá confirmar lo que ha entendido antes de planificar. Los datos de España/Andalucía se basan en fuentes oficiales de 2025 (citadas en cada resultado); verifica siempre con la administración. 'Alderbrook' es una jurisdicción de demostración en inglés.",
    yourSituation: "Tu situación",
    whereLive: "¿Dónde vives?",
    tryExample: "Prueba un ejemplo:",
    describeLabel: "Describe tu situación (ingresos, vivienda, familia, trabajo…)",
    placeholder: "Ejemplo: Perdí mi trabajo el mes pasado. Vivo de alquiler con mis dos hijos y mis ingresos son de unos 950 € al mes…",
    analyzeBtn: "Comprobar qué me corresponde",
    step1: "Paso 1 · ¿Te hemos entendido bien?",
    confirmIntro: "El agente de entrada ha extraído esto de tus palabras. Revisa y corrige lo que esté mal — no se planifica nada hasta que confirmes. Cada dato muestra las palabras de las que procede.",
    confirmBtn: "Los datos son correctos — crear mi plan",
    step2: "Paso 2 · Comprobación de programas, regla a regla",
    step3: "Paso 3 · Tu plan de acción",
    documents: "Documentos que reunir",
    deadlines: "Plazos a recordar",
    printBtn: "Imprimir / guardar este plan",
    traceTitle: "🔍 Cómo razonaron los agentes (traza completa)",
    traceIntro: "Cada paso de abajo ocurrió de verdad, en este orden y con estas duraciones. El verificador audita a los demás agentes antes de que nada llegue a ti.",
    footer: "Claro — creado para la Microsoft Agents League (track Reasoning Agents) con Microsoft Foundry + Foundry IQ. Solo orientación; la decisión final corresponde siempre al organismo competente.",
    analyzing: "Los agentes están leyendo tu situación…",
    replanning: "Recomprobando cada regla con tus datos confirmados…",
    planError: "No se pudo crear el plan. Inténtalo de nuevo.",
    genericError: "Algo ha ido mal.",
    fromYourWords: "De tus palabras:",
    notSure: "— no lo sé —",
    yes: "sí",
    no: "no",
    yourAnswer: "tu respuesta:",
    source: "fuente",
    noDocs: "No hacen falta documentos adicionales.",
    noDeadlines: "No hay plazos urgentes.",
    verifPassed: "🛡️ Auditoría del verificador: SUPERADA — ",
    verifIssues: "⚠️ Auditoría del verificador: incidencias — ",
    verifChecks: "{n} comprobaciones de citas, lógica de estados, consistencia de números y sensatez del perfil ({p} pasada(s)).",
    verifProvisional: " Estos veredictos son provisionales hasta que confirmes tus datos.",
    status: {
      likely_eligible: "✅ Probablemente con derecho",
      not_eligible: "❌ Sin derecho",
      needs_info: "❓ Falta información",
    },
    facts: {
      monthly_income_eur: "Ingresos mensuales del hogar (€)",
      household_size: "Personas en tu hogar",
      age: "Tu edad",
      children_count: "Hijos a tu cargo",
      housing_status: "Tu vivienda",
      employment_status: "Tu situación laboral",
      disability_status: "¿Discapacidad reconocida?",
      disability_degree_pct: "Grado de discapacidad (%)",
      is_carer: "¿Cuidas de una persona dependiente?",
      residency_years: "Años viviendo en la zona",
      savings_eur: "Ahorros del hogar (€)",
    },
    enums: {
      renting: "de alquiler", owner: "en propiedad", with_family: "con familia", homeless: "sin hogar",
      employed: "con empleo", unemployed: "en paro", self_employed: "autónomo/a",
      retired: "jubilado/a", student: "estudiante",
    },
  },
};

// ── Sample personas per language (samples switch jurisdiction too) ───
const SAMPLES = {
  es: [
    { label: "Ana — madre soltera, en paro (Andalucía)", jurisdiction: "es-andalucia",
      text: "Soy madre soltera con dos hijos, en paro, vivo de alquiler, ingresos de unos 950 € al mes, tengo 34 años y llevo 10 años viviendo aquí." },
    { label: "Manuel — con discapacidad reconocida (Andalucía)", jurisdiction: "es-andalucia",
      text: "Tengo 52 años y una discapacidad reconocida del 70%. Vivo solo, no trabajo y mis ingresos son de unos 400 € al mes. Llevo viviendo aquí más de 20 años." },
    { label: "Lucía — cuida de su madre dependiente (Andalucía)", jurisdiction: "es-andalucia",
      text: "Cuido de mi madre, que es dependiente, así que no puedo trabajar a jornada completa. Mi marido trabaja y tenemos una hija. Ingresos de unos 1.700 € al mes y llevamos 20 años aquí." },
  ],
  en: [
    { label: "Ana — single mother, lost her job (demo)", jurisdiction: "alderbrook",
      text: "I'm a single mother with two kids. I lost my job last month. We rent a small flat and my income is about €950 a month now. I am 34 and have lived here for 10 years." },
    { label: "Luis — works part-time with a disability (demo)", jurisdiction: "alderbrook",
      text: "I'm 41 and I have a disability degree of 45%. I work part-time and earn around €1,100 per month. I rent a room and have lived here for 6 years." },
    { label: "María — cares for her mother (demo)", jurisdiction: "alderbrook",
      text: "I care for my mother who needs help all day, so I can't work full time. My husband works and we have one child. Our household income is €1,700 a month and we have lived here for 20 years." },
  ],
};

const FACT_FIELDS = [
  { key: "monthly_income_eur", type: "number" },
  { key: "household_size", type: "number" },
  { key: "age", type: "number" },
  { key: "children_count", type: "number" },
  { key: "housing_status", type: "select", options: ["", "renting", "owner", "with_family", "homeless"] },
  { key: "employment_status", type: "select", options: ["", "employed", "unemployed", "self_employed", "retired", "student"] },
  { key: "disability_status", type: "bool" },
  { key: "disability_degree_pct", type: "number" },
  { key: "is_carer", type: "bool" },
  { key: "residency_years", type: "number" },
  { key: "savings_eur", type: "number" },
];

const $ = (id) => document.getElementById(id);
let locale = "es";
let caseId = null;
let lastAnalysis = null;
let easyRead = false;
let META = { jurisdictions: [], coming_soon: [] };

const tr = (key) => I18N[locale][key];
const localeOf = (jurisdictionId) => {
  const j = META.jurisdictions.find((x) => x.id === jurisdictionId);
  return j ? j.locale : "es";
};

// ── Language & static text ───────────────────────────────────────────
function applyI18n() {
  document.documentElement.lang = locale;
  document.querySelectorAll("[data-i18n]").forEach((element) => {
    element.textContent = tr(element.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    element.placeholder = tr(element.dataset.i18nPlaceholder);
  });
  renderSamples();
}

// Language and jurisdiction are kept consistent: the interface language
// follows the jurisdiction (each corpus is in its administration's language),
// so the user never sees the UI in one language and the rules in another.
$("lang-select").addEventListener("change", (event) => {
  locale = event.target.value;
  applyI18n();
  // Move to a jurisdiction whose language matches (state corpora are in es).
  const current = $("jurisdiction-select").value;
  const target = localeOf(current) === locale
    ? current
    : (META.jurisdictions.find((j) => j.locale === locale) || {}).id;
  renderJurisdictions(target);
});

// Picking a place sets the language to that jurisdiction's language.
$("jurisdiction-select").addEventListener("change", (event) => {
  const chosen = event.target.value;
  const newLocale = localeOf(chosen);
  if (newLocale !== locale) {
    locale = newLocale;
    $("lang-select").value = locale;
    applyI18n();
  }
  renderJurisdictions(chosen);
});

function renderJurisdictions(selectedId) {
  const select = $("jurisdiction-select");
  const keep = selectedId || select.value;
  select.textContent = "";
  META.jurisdictions.forEach((jurisdiction) => {
    const option = document.createElement("option");
    option.value = jurisdiction.id;
    option.textContent = jurisdiction["label_" + locale] || jurisdiction.label_es;
    select.appendChild(option);
  });
  // Advertise scalability: other regions, shown but not yet selectable.
  const soonWord = locale === "es" ? "próximamente" : "coming soon";
  (META.coming_soon || []).forEach((entry) => {
    const option = document.createElement("option");
    option.disabled = true;
    option.textContent = (entry[locale] || entry.es) + " · " + soonWord;
    select.appendChild(option);
  });
  if (keep && [...select.options].some((o) => o.value === keep && !o.disabled)) {
    select.value = keep;
  } else {
    const match = META.jurisdictions.find((j) => j.locale === locale);
    if (match) select.value = match.id;
  }
}

function renderSamples() {
  const container = $("sample-buttons");
  container.textContent = "";
  SAMPLES[locale].forEach((sample) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "sample-btn";
    button.textContent = sample.label;
    button.addEventListener("click", () => {
      $("narrative").value = sample.text;
      const select = $("jurisdiction-select");
      if ([...select.options].some((o) => o.value === sample.jurisdiction)) {
        select.value = sample.jurisdiction;
      }
      $("narrative").focus();
    });
    container.appendChild(button);
  });
}

// ── Jurisdictions from the backend ───────────────────────────────────
async function loadMeta() {
  try {
    const response = await fetch("/api/meta");
    META = await response.json();
    const preferred = META.jurisdictions.find((j) => j.locale === locale);
    renderJurisdictions(preferred ? preferred.id : undefined);
  } catch (e) { /* offline page preview: selector stays empty */ }
}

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

// ── Phase 1: analyze ─────────────────────────────────────────────────
$("narrative-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const narrative = $("narrative").value.trim();
  setStatus(tr("analyzing"));
  $("analyze-btn").disabled = true;
  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        narrative: narrative,
        locale: locale,
        jurisdiction: $("jurisdiction-select").value || "alderbrook",
      }),
    });
    if (!response.ok) {
      const err = await response.json();
      throw new Error(err.detail && err.detail.message ? err.detail.message : tr("genericError"));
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
  setStatus(tr("replanning"));
  $("confirm-btn").disabled = true;
  try {
    const response = await fetch("/api/plan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ case_id: caseId, corrected_facts: corrected }),
    });
    if (!response.ok) throw new Error(tr("planError"));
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
    label.textContent = I18N[locale].facts[field.key];
    wrapper.appendChild(label);

    let input;
    if (field.type === "select" || field.type === "bool") {
      input = document.createElement("select");
      const options = field.type === "bool" ? ["", "yes", "no"] : field.options;
      options.forEach((option) => {
        const element = document.createElement("option");
        element.value = option;
        element.textContent =
          option === "" ? tr("notSure")
          : field.type === "bool" ? tr(option)
          : I18N[locale].enums[option] || option;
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
      quote.textContent = tr("fromYourWords") + ' "' + known.source_quote + '"';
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
    (verification.passed ? tr("verifPassed") : tr("verifIssues")) +
    tr("verifChecks").replace("{n}", verification.checks_run).replace("{p}", verification.iterations) +
    (provisional ? tr("verifProvisional") : "");

  const container = $("verdicts");
  container.textContent = "";
  verdicts.forEach((verdict) => {
    const statusText = I18N[locale].status[verdict.status];
    const card = document.createElement("article");
    card.className = "verdict-card " + verdict.status;
    card.setAttribute("aria-label", verdict.program_name + ": " + statusText);

    const head = document.createElement("div");
    head.className = "verdict-head";
    const title = document.createElement("h3");
    title.className = "verdict-title";
    title.textContent = verdict.program_name;
    const badge = document.createElement("span");
    badge.className = "badge " + verdict.status;
    badge.textContent = statusText;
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
      body.appendChild(document.createTextNode(
        criterion.label + " — " + tr("yourAnswer") + " " + criterion.actual + ". "));

      if (criterion.citation) {
        const quoteId = "quote-" + verdict.program_id + "-" + index;
        const citeButton = document.createElement("button");
        citeButton.type = "button";
        citeButton.className = "cite-btn";
        citeButton.textContent = tr("source") + " " + criterion.citation.section;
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

  fillList("plan-docs", plan.documents, tr("noDocs"));
  fillList("plan-deadlines", plan.deadlines, tr("noDeadlines"));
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

["confirm-heading", "plan-heading"].forEach((id) => $(id).setAttribute("tabindex", "-1"));

$("lang-select").value = locale;  // default to Spanish
applyI18n();
loadMeta();
