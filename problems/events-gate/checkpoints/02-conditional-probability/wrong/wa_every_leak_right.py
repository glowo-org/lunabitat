"""Takes all leaked questions away from the right answers, also those that A got wrong."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / a, "clean": (r - a) / (1 - a)}
