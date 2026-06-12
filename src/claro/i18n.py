"""Localization catalogs for agent-generated text.

Two locales ship today (en, es); adding one means adding a catalog here,
sample narratives in the UI, and — for offline mode — extraction patterns
in the Intake agent. In live mode the Foundry model writes directly in the
user's language, but every string a *deterministic* path can emit must
exist here: the offline system is a first-class product, not a stub.

Program-specific text (names, criterion labels, section passages) is NOT
here — it lives with each jurisdiction's corpus, in that corpus's language.
"""

from typing import Any, Dict

SUPPORTED_LOCALES = ("en", "es")
DEFAULT_LOCALE = "en"

_CATALOG: Dict[str, Dict[str, Any]] = {
    "en": {
        # rule engine
        "op_text": {
            "eq": "is", "ne": "is not", "gte": "is at least", "lte": "is at most",
            "gt": "is more than", "lt": "is less than", "in": "is one of",
            "is_true": "is yes", "is_false": "is no",
        },
        "yes": "yes",
        "no": "no",
        "not_provided": "not provided",
        "unknown_fact": "We don't know this about your situation yet.",
        "uncomparable": "The provided value could not be compared to this rule.",
        "satisfies": "Your answer ({value}) satisfies this requirement.",
        "not_satisfies": "Your answer ({value}) does not satisfy this requirement.",
        "disqualifies": "This rule disqualifies you: ",
        "disqualifier_clear": "This disqualifier does not apply to you.",
        # reasoner
        "verdict": {
            "likely_eligible": "Based on what you told us, you likely qualify for {name}.",
            "not_eligible": "Based on what you told us, you do not appear to qualify for {name}.",
            "needs_info": "We need a bit more information to know if you qualify for {name}.",
        },
        "easy": {
            "likely_eligible": "Good news. You can probably get this help: {name}.",
            "not_eligible": "You probably cannot get this help: {name}.",
            "needs_info": "We are not sure yet about: {name}. We need more answers from you.",
        },
        "crit_failed": "✗ {label} — your answer: {actual}.",
        "crit_unknown": "? {label} — we still need this.",
        "easy_tell_us": "Tell us: {label}.",
        # planner
        "step_confirm_title": "Confirm {question}",
        "step_confirm_detail": "{evidence}. Once confirmed, Claro can settle your eligibility for {program}.",
        "step_confirm_easy": "Find this paper: {evidence}.",
        "step_apply_title": "Apply for {program}",
        "step_apply_detail": "{how} Benefit: {benefit}. {deadline}",
        "step_apply_easy": "Ask for this help: {program}. {deadline}",
        "step_proof_title": "Keep proof of every application",
        "step_proof_detail": "Save submission receipts and reference numbers; agencies may take weeks to reply and proof protects your application date.",
        "step_proof_easy": "Keep all papers and receipts in one folder.",
        "fallback_evidence": "A document that proves this",
        "disclaimer": "Claro is an AI assistant and this plan is guidance, not a decision. Final eligibility is always determined by the issuing agency. This demo uses a fictional sample corpus.",
        "fact_question": {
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
        },
        "fact_evidence": {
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
        },
        # guardrails
        "guard_empty": "Please describe your situation so we can check which programs may help.",
        "guard_too_long": "Your description is too long ({length} characters). Please keep it under {limit}.",
        "guard_injection": "Part of your message looks like an instruction to the AI system rather than a description of your situation. Please describe your circumstances in your own words.",
        "guard_scope": "Claro only helps with public support programs and benefit paperwork. It can't help with that request.",
        # orchestrator
        "confirmed_by_user": "confirmed by user",
    },
    "es": {
        "op_text": {
            "eq": "es", "ne": "no es", "gte": "es como mínimo", "lte": "es como máximo",
            "gt": "es más de", "lt": "es menos de", "in": "es uno de",
            "is_true": "es sí", "is_false": "es no",
        },
        "yes": "sí",
        "no": "no",
        "not_provided": "sin datos",
        "unknown_fact": "Todavía no sabemos esto de tu situación.",
        "uncomparable": "El valor indicado no se pudo comparar con esta regla.",
        "satisfies": "Tu respuesta ({value}) cumple este requisito.",
        "not_satisfies": "Tu respuesta ({value}) no cumple este requisito.",
        "disqualifies": "Esta regla te excluye: ",
        "disqualifier_clear": "Esta causa de exclusión no se aplica en tu caso.",
        "verdict": {
            "likely_eligible": "Según lo que nos has contado, probablemente tienes derecho a {name}.",
            "not_eligible": "Según lo que nos has contado, no parece que tengas derecho a {name}.",
            "needs_info": "Necesitamos algo más de información para saber si tienes derecho a {name}.",
        },
        "easy": {
            "likely_eligible": "Buenas noticias. Seguramente puedes recibir esta ayuda: {name}.",
            "not_eligible": "Seguramente no puedes recibir esta ayuda: {name}.",
            "needs_info": "Aún no estamos seguros de: {name}. Necesitamos más respuestas tuyas.",
        },
        "crit_failed": "✗ {label} — tu respuesta: {actual}.",
        "crit_unknown": "? {label} — aún nos falta este dato.",
        "easy_tell_us": "Dinos: {label}.",
        "step_confirm_title": "Confirma {question}",
        "step_confirm_detail": "{evidence}. En cuanto lo confirmes, Claro podrá resolver tu derecho a {program}.",
        "step_confirm_easy": "Busca este papel: {evidence}.",
        "step_apply_title": "Solicita {program}",
        "step_apply_detail": "{how} Ayuda: {benefit}. {deadline}",
        "step_apply_easy": "Pide esta ayuda: {program}. {deadline}",
        "step_proof_title": "Guarda el justificante de cada solicitud",
        "step_proof_detail": "Conserva los resguardos y números de referencia; las administraciones pueden tardar semanas en responder y el justificante protege tu fecha de solicitud.",
        "step_proof_easy": "Guarda todos los papeles y resguardos en una carpeta.",
        "fallback_evidence": "Un documento que lo demuestre",
        "disclaimer": "Claro es un asistente de IA y este plan es orientación, no una decisión. El derecho definitivo lo determina siempre el organismo competente. Esta demo usa un corpus de muestra ficticio.",
        "fact_question": {
            "monthly_income_eur": "los ingresos mensuales totales de tu hogar",
            "household_size": "cuántas personas viven en tu hogar",
            "age": "tu edad",
            "disability_status": "si tienes una discapacidad reconocida",
            "disability_degree_pct": "tu grado de discapacidad reconocido (%)",
            "is_carer": "si cuidas de una persona dependiente",
            "children_count": "cuántos hijos a tu cargo viven contigo",
            "employment_status": "tu situación laboral actual",
            "housing_status": "si vives de alquiler o en vivienda propia",
            "residency_years": "cuánto tiempo llevas viviendo en la zona",
            "savings_eur": "los ahorros de tu hogar",
        },
        "fact_evidence": {
            "monthly_income_eur": "Nóminas recientes o extracto bancario con los ingresos mensuales",
            "household_size": "Certificado de empadronamiento con los miembros del hogar",
            "age": "Documento de identidad con la fecha de nacimiento",
            "disability_status": "Certificado oficial de reconocimiento de discapacidad",
            "disability_degree_pct": "Certificado oficial de discapacidad con el grado (%)",
            "is_carer": "Declaración de la situación de cuidados o certificado de dependencia",
            "children_count": "Libro de familia o certificados de nacimiento",
            "employment_status": "Contrato de trabajo o inscripción como demandante de empleo",
            "housing_status": "Contrato de alquiler o escritura de la vivienda",
            "residency_years": "Certificado histórico de empadronamiento",
            "savings_eur": "Extracto bancario con el saldo actual",
        },
        "guard_empty": "Cuéntanos tu situación para poder comprobar qué ayudas pueden corresponderte.",
        "guard_too_long": "Tu descripción es demasiado larga ({length} caracteres). Por favor, no superes {limit}.",
        "guard_injection": "Parte de tu mensaje parece una instrucción para el sistema de IA y no una descripción de tu situación. Por favor, cuéntanos tus circunstancias con tus propias palabras.",
        "guard_scope": "Claro solo ayuda con programas de ayudas públicas y sus trámites. No puede ayudarte con esa petición.",
        "confirmed_by_user": "confirmado por la persona usuaria",
    },
}


def normalize_locale(locale: str) -> str:
    locale = (locale or DEFAULT_LOCALE).split("-")[0].lower()
    return locale if locale in SUPPORTED_LOCALES else DEFAULT_LOCALE


def t(locale: str, key: str, **kwargs: Any) -> str:
    """Translate a flat key, with str.format interpolation."""
    value = _CATALOG[normalize_locale(locale)][key]
    return value.format(**kwargs) if kwargs else value


def tmap(locale: str, key: str) -> Dict[str, str]:
    """Return a nested mapping (verdict templates, fact questions...)."""
    return _CATALOG[normalize_locale(locale)][key]
