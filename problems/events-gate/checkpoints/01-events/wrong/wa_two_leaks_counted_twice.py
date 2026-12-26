"""Adds the leaked questions and the leaked follow-ups, so a pair with two leaks counts twice."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    u, m = p["after_leaked"] / 100, p["after_clean"] / 100
    each = a * u + (1 - a) * m
    return {"neither": 1 - (a + b - c), "some": a + each}
