"""Gives the new grey, not the change."""


def answer(p):
    a, b, (k, q, r, _) = p["a"], p["b"], p["k"]
    ga, gb = 2 * k * a + q * b, q * a + 2 * r * b
    da = p["da"]
    return {"makeup": b - ga * da / gb}
