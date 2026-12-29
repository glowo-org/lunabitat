"""Only the word before counts as a neighbour."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": c + (n - 1) * c**2}
