"""Every gap counted at its first word and at its last word."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 2 * (c + (n - 1) * c * (1 - c))}
