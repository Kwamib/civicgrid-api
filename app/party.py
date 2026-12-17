"""When the public API shows a mayor's party.

Party is shown only for cities of PARTY_MIN_POPULATION or more, and only when
the stored value is a real party. Smaller cities, and values like
"Nonpartisan" or "Unknown", come back as null. Most city races are nonpartisan
and party below this size isn't verified. The website applies the same rule
(civicgrid-web src/lib/cities.ts displayParty).

Admin and review endpoints still read the raw political_party column.
"""

PARTY_MIN_POPULATION = 250_000

# Stored values that describe the race or a gap, not the person's party.
_NOT_A_PARTY = ("", "nonpartisan", "unknown", "none")


def public_party_sql(leader: str = "l", city: str = "c") -> str:
    """SQL expression: the leader's party if it may be shown, else null.

    leader and city are the table aliases used in the calling query. They are
    fixed strings from our own code, never user input.
    """
    blocked = ", ".join(f"'{v}'" for v in _NOT_A_PARTY)
    return (
        f"(case when coalesce({city}.population, 0) >= {PARTY_MIN_POPULATION} "
        f"and lower(btrim(coalesce({leader}.political_party, ''))) not in ({blocked}) "
        f"then {leader}.political_party end)"
    )


PUBLIC_PARTY_SQL = public_party_sql()
