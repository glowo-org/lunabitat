"""Keeps the number c at the end, instead of the slope 0."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a + q * b + c, q * a + 2 * r * b + c]}
