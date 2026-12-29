"""The chance to be seen in the place of the chance to be hidden."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * (1 - c) ** 2 + (n - 2) * (1 - c) ** 3}
