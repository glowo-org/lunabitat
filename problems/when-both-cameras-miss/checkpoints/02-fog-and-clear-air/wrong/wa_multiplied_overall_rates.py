"""The classic: multiplies what each camera misses of all pedestrians, as if the weather did not matter."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    a, b = f * qa + (1 - f) * ra, f * qb + (1 - f) * rb
    return {"both": 1000 * a * b, "naive": 1000 * a * b}
