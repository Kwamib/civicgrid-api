"""The public party rule (app/party.py): pure string checks, no database."""

from app.party import PARTY_MIN_POPULATION, PUBLIC_PARTY_SQL, public_party_sql


def test_threshold_is_250k():
    assert PARTY_MIN_POPULATION == 250_000
    assert ">= 250000" in PUBLIC_PARTY_SQL


def test_blocks_values_that_are_not_a_party():
    for v in ("''", "'nonpartisan'", "'unknown'", "'none'"):
        assert v in PUBLIC_PARTY_SQL


def test_uses_the_given_aliases():
    sql = public_party_sql("x", "y")
    assert "y.population" in sql and "x.political_party" in sql
    assert "l.political_party" not in sql
