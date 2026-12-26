"""Adds the share of leaked questions and the rate after a clean one, without the clean questions on the path."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": a + m}
