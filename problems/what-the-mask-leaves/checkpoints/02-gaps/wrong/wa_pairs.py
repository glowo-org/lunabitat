"""Pairs of hidden words side by side."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": (n - 1) * c**2}
