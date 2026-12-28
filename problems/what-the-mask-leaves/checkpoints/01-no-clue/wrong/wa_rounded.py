"""The right average, rounded to a whole number."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": round(2 * c**2 + (n - 2) * c**3)}
