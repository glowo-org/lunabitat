"""Divides by the right answers: how many of them have leaked, not how many leaked questions are right."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / r, "clean": (r - j) / r}
