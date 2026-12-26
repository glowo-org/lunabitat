"""Gives the number of the log itself for the number that independent misses would give."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / a, "expected": both}
