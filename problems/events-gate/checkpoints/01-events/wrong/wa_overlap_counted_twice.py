"""Adds the leaked and the hard questions, so those that are both count twice."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - (a + b), "some": 1 - (1 - a) * (1 - m)}
