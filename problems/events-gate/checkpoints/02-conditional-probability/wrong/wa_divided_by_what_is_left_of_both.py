"""Crosses out only the questions that are leaked and right, and divides by what is left: the leaked questions that A got wrong are still in it."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / a, "clean": (r - j) / (1 - j)}
