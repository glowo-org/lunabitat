"""A word at an end never has a clue."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * c + (n - 2) * c**3}
