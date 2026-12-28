"""The chances of a word and its neighbours added, not multiplied."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * 2 * c + (n - 2) * 3 * c}
