"""Divides all right answers by the clean questions, those on leaked questions included."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / a, "clean": r / (1 - a)}
