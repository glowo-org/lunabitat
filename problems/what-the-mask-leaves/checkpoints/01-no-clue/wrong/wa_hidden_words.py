"""All hidden words."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": n * c}
