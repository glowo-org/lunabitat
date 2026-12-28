"""Adds the two slopes into one, and gives it to both pixels."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [*[2 * p * a + q * b + q * a + 2 * r * b] * 2]}
