"""The gaps and the pieces between them."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 1 + 2 * (n - 1) * c * (1 - c)}
