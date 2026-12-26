"""Divides by all pedestrians that at least one camera missed."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / (a + b - both), "expected": a * b / n}
