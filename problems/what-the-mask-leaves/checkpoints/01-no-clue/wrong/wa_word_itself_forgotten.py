"""Only the neighbours have to be hidden, not the word itself."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": 2 * c + (n - 2) * c**2}
