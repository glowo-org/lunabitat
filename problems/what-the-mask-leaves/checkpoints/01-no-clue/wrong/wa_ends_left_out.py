"""Only words with a neighbour on both sides are counted."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": (n - 2) * c**3}
