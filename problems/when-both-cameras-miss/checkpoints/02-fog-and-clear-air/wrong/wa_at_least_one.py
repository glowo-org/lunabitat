"""Counts the pedestrians that at least one camera misses."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    a, b = f * qa + (1 - f) * ra, f * qb + (1 - f) * rb
    both = f * qa * qb + (1 - f) * ra * rb
    return {"both": 1000 * (a + b - both), "naive": 1000 * (a + b - a * b)}
