"""A single hidden word is not counted as a gap."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": c**2 + (n - 2) * (1 - c) * c**2}
