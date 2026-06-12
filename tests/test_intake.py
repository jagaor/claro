"""Deterministic fact extraction from plain-language narratives."""

from claro.agents.intake import HeuristicExtractor

extractor = HeuristicExtractor()


def test_single_mother_narrative():
    facts = extractor.extract(
        "I'm a single mother with two kids. I lost my job last month. "
        "We rent a small flat and my income is about €950 a month now. "
        "I am 34 and have lived here for 10 years."
    )
    assert facts["children_count"].value == 2
    assert facts["employment_status"].value == "unemployed"
    assert facts["housing_status"].value == "renting"
    assert facts["monthly_income_eur"].value == 950
    assert facts["age"].value == 34
    assert facts["household_size"].value == 3
    assert facts["residency_years"].value == 10


def test_disability_narrative():
    facts = extractor.extract(
        "I am 41 and I have a disability degree of 45%. I work part-time "
        "and earn around 1.100 € per month."
    )
    assert facts["disability_status"].value is True
    assert facts["disability_degree_pct"].value == 45
    assert facts["employment_status"].value == "employed"


def test_carer_narrative():
    facts = extractor.extract(
        "I care for my mother who needs help all day. My husband works and "
        "we have one child. Our household income is €1,700 a month."
    )
    assert facts["is_carer"].value is True
    assert facts["children_count"].value == 1
    assert facts["monthly_income_eur"].value == 1700


def test_every_fact_records_source_quote():
    facts = extractor.extract("I'm 34 and we rent a flat.")
    for fact in facts.values():
        assert fact.source_quote
