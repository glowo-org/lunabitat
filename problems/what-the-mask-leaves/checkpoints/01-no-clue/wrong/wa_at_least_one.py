"""The chance that there is such a word at all, as if the words were independent."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 1 - (1 - c**2) ** 2 * (1 - c**3) ** (n - 2)}
