"""Hidden words with a hidden word after them."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": (n - 1) * c**2}
