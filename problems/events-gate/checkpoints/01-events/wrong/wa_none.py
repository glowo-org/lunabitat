"""Gives the pairs without any leak, and forgets to take them away from the whole."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": (1 - a) * (1 - m)}
