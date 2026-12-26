"""Lets the two scores add up to 1."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / a, "clean": 1 - j / a}
