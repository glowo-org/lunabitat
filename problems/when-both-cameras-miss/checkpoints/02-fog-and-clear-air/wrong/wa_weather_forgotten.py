"""Adds the two products without the shares of the weathers."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    a, b = f * qa + (1 - f) * ra, f * qb + (1 - f) * rb
    return {"both": 1000 * (qa * qb + ra * rb), "naive": 1000 * a * b}
