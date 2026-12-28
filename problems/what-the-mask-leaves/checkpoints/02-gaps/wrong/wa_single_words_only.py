"""Only the gaps of one word."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 2 * c * (1 - c) + (n - 2) * c * (1 - c) ** 2}
