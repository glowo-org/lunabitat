"""The slope of p a^2 as 2 p."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [2 * p + q * b, q * a + 2 * r]}
