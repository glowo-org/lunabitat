"""A hidden word has no clue as soon as one of its neighbours is hidden."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * c**2 + (n - 2) * c * (1 - (1 - c) ** 2)}
