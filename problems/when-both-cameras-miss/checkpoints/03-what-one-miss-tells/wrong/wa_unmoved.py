"""Lets the miss tell nothing: the share of fog as before, and what B misses of all pedestrians."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    return {"fog": f, "next": f * qb + (1 - f) * rb}
