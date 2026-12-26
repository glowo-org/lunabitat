"""Gives the score on the whole test for both groups."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": r, "clean": r}
