"""Gives how often A misses in fog for how likely fog is when A misses."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = qa
    return {"fog": fog, "next": fog * qb + (1 - fog) * rb}
