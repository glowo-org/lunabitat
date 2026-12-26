"""Lets B miss as large a share of the pedestrians that A missed as of those that A saw: then B misses fewer in total than in the log."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    return {"given": both / a, "expected": a * (b - both) / (n - a)}
