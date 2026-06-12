"""Legal constants and derived-threshold computation (Spain, 2025 figures).

Several Spanish benefits don't have a fixed income ceiling — the ceiling is
*computed* from the IPREM index and the composition of the household. Doing
that maths is exactly the kind of step Claro must never delegate to an LLM,
so it lives here, deterministically, with the official sources cited.

`derive_facts` runs right after intake and adds computed facts (e.g. the
applicable income ceiling for a given household) that the rule trees then
reference via `value_fact`. If the inputs needed for a computation are
unknown, the derived fact is simply absent → the criterion evaluates to
"unknown" → the verdict is "needs_info". Never a guess.

Sources (verified June 2026, 2025 figures):
- IPREM 2025 (14 pagas, 8.400 €/año): Ley de PGE / MITECO bono social.
- IMV renta garantizada individual 2025 (658,81 €/mes; +30% por miembro,
  máx. 220%): Seguridad Social / inclusion.gob.es.
- Bono social eléctrico (umbral 1,5×IPREM; +0,3 IPREM por adulto adicional,
  +0,5 por menor): RD 897/2017 / MITECO.
These are reproduced for a fictional-friendly DEMO and must be re-verified
against the BOE before any real-world use.
"""

from typing import Dict, Optional

from .models import CaseProfile, FactValue

# ── Official constants (2025) ────────────────────────────────────────
IPREM_14_ANUAL_2025 = 8400.0  # €/year, IPREM with 14 payments
IPREM_MENSUAL_2025 = IPREM_14_ANUAL_2025 / 12  # 700,00 €/month

IMV_RENTA_GARANTIZADA_INDIVIDUAL_MENSUAL_2025 = 658.81  # €/month, 1 adult
IMV_INCREMENTO_POR_MIEMBRO = 0.30  # +30% per extra member
IMV_FACTOR_MAXIMO = 2.20  # capped at 220%

BONO_ELECTRICO_BASE_IPREM = 1.5  # 1,5×IPREM for a single person
BONO_ELECTRICO_INCR_ADULTO = 0.3  # +0,3 IPREM per additional adult
BONO_ELECTRICO_INCR_MENOR = 0.5  # +0,5 IPREM per minor

_DERIVED_SOURCE = "calculado por Claro a partir de tus datos (IPREM 2025: 8.400 €/año)"


def _imv_renta_garantizada(household_size: int) -> float:
    factor = min(
        1 + IMV_INCREMENTO_POR_MIEMBRO * (household_size - 1), IMV_FACTOR_MAXIMO
    )
    return round(IMV_RENTA_GARANTIZADA_INDIVIDUAL_MENSUAL_2025 * factor, 2)


def _bono_electrico_limite_mensual(adults: int, minors: int) -> float:
    additional_adults = max(adults - 1, 0)
    factor = (
        BONO_ELECTRICO_BASE_IPREM
        + BONO_ELECTRICO_INCR_ADULTO * additional_adults
        + BONO_ELECTRICO_INCR_MENOR * minors
    )
    return round(factor * IPREM_14_ANUAL_2025 / 12, 2)


def derive_facts(profile: CaseProfile) -> Dict[str, FactValue]:
    """Compute household-dependent thresholds and add them to the profile.

    Returns the dict of newly derived facts (also merged into profile.facts).
    """
    derived: Dict[str, FactValue] = {}

    def add(name: str, value: float) -> None:
        fv = FactValue(value=value, source_quote=_DERIVED_SOURCE, confidence=1.0)
        derived[name] = fv
        profile.facts[name] = fv

    household = profile.value_of("household_size")
    children = profile.value_of("children_count")

    if isinstance(household, (int, float)) and household >= 1:
        add("imv_renta_garantizada_eur", _imv_renta_garantizada(int(household)))

        # Adults/minors needed for the electricity-bonus ceiling.
        minors = int(children) if isinstance(children, (int, float)) else 0
        adults = int(household) - minors
        if adults >= 1:
            add(
                "bono_electrico_limite_renta_eur",
                _bono_electrico_limite_mensual(adults, minors),
            )

    return derived
