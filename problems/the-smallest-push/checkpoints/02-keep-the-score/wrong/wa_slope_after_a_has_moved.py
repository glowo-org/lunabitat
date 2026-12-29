"""Takes the slope in b at the new a, not in the photo."""


def answer(p):
    a, b, (k, q, r, _) = p["a"], p["b"], p["k"]
    ga, gb = 2 * k * a + q * b, q * a + 2 * r * b
    da = p["da"]
    return {"makeup": -ga * da / (gb + q * da)}
