"""Multiplies "fog, and A misses" by "fog, and B misses", so the share of the fog goes in twice; the same for clear air."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    a, b = f * qa + (1 - f) * ra, f * qb + (1 - f) * rb
    both = (f * qa) * (f * qb) + ((1 - f) * ra) * ((1 - f) * rb)
    return {"both": 1000 * both, "naive": 1000 * a * b}
