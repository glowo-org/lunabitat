"""Lets both greys change at once: q ab gets the slope q (a + b)."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a + q * (a + b), 2 * r * b + q * (a + b)]}
