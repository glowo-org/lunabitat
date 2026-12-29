"""Words that can be seen, with hidden neighbours."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * (1 - c) * c + (n - 2) * (1 - c) * c**2}
