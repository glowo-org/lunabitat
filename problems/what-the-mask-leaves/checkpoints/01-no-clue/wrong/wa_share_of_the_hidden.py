"""The share of the hidden words, not how many they are."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"no_clue": (2 * c**2 + (n - 2) * c**3) / (n * c)}
