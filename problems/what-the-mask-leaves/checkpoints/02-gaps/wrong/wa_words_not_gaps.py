"""The hidden words, not the gaps."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": n * c}
