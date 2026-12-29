"""Divides the score by the grey: no slope, but a mean."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [(p * a * a + q * a * b + r * b * b + c) / a, (p * a * a + q * a * b + r * b * b + c) / b]}
