"""Stops at the products: fog and a miss of A, and a miss of both, not divided by all misses of A."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    return {"fog": f * qa, "next": f * qa * qb + (1 - f) * ra * rb}
