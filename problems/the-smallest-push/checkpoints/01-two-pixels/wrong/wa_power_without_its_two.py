"""The slope of p a^2 as p a."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [p * a + q * b, q * a + r * b]}
