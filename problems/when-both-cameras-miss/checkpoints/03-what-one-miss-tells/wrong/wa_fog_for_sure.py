"""Takes the miss of A as a proof of fog."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    return {"fog": 1, "next": qb}
