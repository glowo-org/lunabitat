"""Stops at the shares of the whole test, and does not divide by the group."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j, "clean": r - j}
