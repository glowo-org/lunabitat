"""A slip in the sign of the term with ab."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a - q * b, 2 * r * b - q * a]}
