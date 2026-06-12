"""Rule engine: operators, aggregation, three-valued logic."""

from claro.models import CaseProfile, FactValue
from claro.rules import evaluate_tree, missing_facts, verdict_status


def profile_with(**facts):
    return CaseProfile(
        facts={k: FactValue(value=v) for k, v in facts.items()}
    )


SECTIONS = {"§1": ("Rule", "The rule text.")}


def leaf(fact, op, value):
    return {"fact": fact, "op": op, "value": value, "cite": "§1"}


def test_leaf_met_and_not_met():
    p = profile_with(monthly_income_eur=900)
    status, results = evaluate_tree(
        leaf("monthly_income_eur", "lte", 1600), p, "x", SECTIONS, "src"
    )
    assert status == "met"
    assert results[0].citation is not None

    status, _ = evaluate_tree(
        leaf("monthly_income_eur", "lte", 800), p, "x", SECTIONS, "src"
    )
    assert status == "not_met"


def test_missing_fact_is_unknown_never_guessed():
    p = profile_with()
    status, results = evaluate_tree(
        leaf("age", "gte", 18), p, "x", SECTIONS, "src"
    )
    assert status == "unknown"
    assert results[0].actual == "not provided"


def test_all_of_aggregation():
    p = profile_with(age=30)  # income missing
    tree = {"all_of": [leaf("age", "gte", 18), leaf("monthly_income_eur", "lte", 1600)]}
    status, results = evaluate_tree(tree, p, "x", SECTIONS, "src")
    assert status == "unknown"
    assert missing_facts(results) == ["monthly_income_eur"]

    p = profile_with(age=15, monthly_income_eur=100)
    status, _ = evaluate_tree(tree, p, "x", SECTIONS, "src")
    assert status == "not_met"  # one hard failure beats one met


def test_any_of_met_with_unknown_branch():
    p = profile_with(employment_status="unemployed")  # income unknown
    tree = {
        "any_of": [
            leaf("monthly_income_eur", "lte", 1100),
            leaf("employment_status", "eq", "unemployed"),
        ]
    }
    status, _ = evaluate_tree(tree, p, "x", SECTIONS, "src")
    assert status == "met"


def test_none_of_disqualifier():
    tree = {"none_of": [leaf("savings_eur", "gt", 20000)]}
    status, results = evaluate_tree(
        tree, profile_with(savings_eur=50000), "x", SECTIONS, "src"
    )
    assert status == "not_met"
    assert "disqualif" in results[0].explanation.lower()

    status, _ = evaluate_tree(tree, profile_with(savings_eur=500), "x", SECTIONS, "src")
    assert status == "met"


def test_verdict_status_mapping():
    assert verdict_status("met") == "likely_eligible"
    assert verdict_status("not_met") == "not_eligible"
    assert verdict_status("unknown") == "needs_info"
