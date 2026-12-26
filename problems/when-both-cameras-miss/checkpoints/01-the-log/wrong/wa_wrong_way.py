"""Gives the share that A missed of those that B missed."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / b, "expected": a * b / n}
