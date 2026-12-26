"""Gives probabilities, not numbers out of 1,000 pedestrians."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    a, b = f * qa + (1 - f) * ra, f * qb + (1 - f) * rb
    both = f * qa * qb + (1 - f) * ra * rb
    return {"both": both, "naive": a * b}
