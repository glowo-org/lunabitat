"""A slip of sign: the grey of slope k on the wrong side of the middle grey."""


def answer(p):
    return {"xk": (1 + (p["k"] - 1) / p["a"]) / 2}
