"""Finds what share of all follow-ups have leaked, and multiplies as if the question told nothing about it."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    u, m = p["after_leaked"] / 100, p["after_clean"] / 100
    each = a * u + (1 - a) * m
    return {"neither": 1 - (a + b - c), "some": 1 - (1 - a) * (1 - each)}
