"""Hidden words whose neighbours can all be seen."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * c * (1 - c) + (n - 2) * c * (1 - c) ** 2}
