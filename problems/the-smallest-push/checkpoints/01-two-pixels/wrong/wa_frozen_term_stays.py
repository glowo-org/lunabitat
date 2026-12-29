"""Keeps the term that holds only the other pixel, instead of the slope 0."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a + q * b + r * b * b, q * a + 2 * r * b + p * a * a]}
