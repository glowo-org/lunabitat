"""Off by a little more than the form allows, in one box."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p * a + q * b, (q * a + 2 * r * b) * (1 + 1.5e-4) + (1.5e-4 if q * a + 2 * r * b > 0 else -1.5e-4)]}
