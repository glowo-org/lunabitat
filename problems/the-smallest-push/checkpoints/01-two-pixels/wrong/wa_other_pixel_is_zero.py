"""Loses the term with ab, as if the pixel that is held still were black."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a, 2 * r * b]}
