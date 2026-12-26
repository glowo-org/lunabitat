"""Looks for the grey that becomes k times as light, f(x)/x = k, instead of the grey of slope k."""


def answer(p):
    return {"xk": 1 - (p["k"] - 1) / p["a"]}
