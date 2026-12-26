"""Starts from what the first pull alone had left, not from the whole run."""


def answer(p):
    a, b = p["better"], p["worse"]
    good = a / (a + b)
    return {"tried": good * a + (1 - good) * b, "other": (1 - good) * a + good * b}
