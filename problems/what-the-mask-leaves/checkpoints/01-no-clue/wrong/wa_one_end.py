"""Only the first word has one neighbour; the last one is taken for a word in the middle."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": c**2 + (n - 1) * c**3}
