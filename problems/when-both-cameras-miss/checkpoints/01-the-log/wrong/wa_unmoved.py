"""Gives the share that B misses of all pedestrians, as if the log had shown independent misses."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": b / n, "expected": a * b / n}
