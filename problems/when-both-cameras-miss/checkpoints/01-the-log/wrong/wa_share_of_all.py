"""Divides by all pedestrians, not by those that A missed."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / n, "expected": a * b / n}
