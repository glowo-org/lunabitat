"""Leaves out the pairs in which both have leaked."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    u, m = p["after_leaked"] / 100, p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": a * (1 - u) + (1 - a) * m}
