"""Stops at the step 1/10: the grey from which the slope over that step is k."""


def answer(p):
    return {"xk": (1 - (p["k"] - 1) / p["a"]) / 2 - 0.05}
