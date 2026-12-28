"""The slope in b in the top box, the slope in a in the bottom box."""


def answer(p):
    a, b, (p, q, r, c) = p["a"], p["b"], p["k"]
    return {"slopes": [q * a + 2 * r * b, 2 * p * a + q * b]}
