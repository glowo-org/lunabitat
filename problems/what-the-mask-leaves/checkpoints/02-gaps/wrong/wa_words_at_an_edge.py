"""Hidden words with a seen word beside them, at the edge of a gap."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": 2 * c * (1 - c) + (n - 2) * c * (1 - c**2)}
