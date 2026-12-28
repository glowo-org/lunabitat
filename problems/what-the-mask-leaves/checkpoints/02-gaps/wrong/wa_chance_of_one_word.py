"""The average for one word, not for the text."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": (c + (n - 1) * c * (1 - c)) / n}
