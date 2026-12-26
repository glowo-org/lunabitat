"""Follows the path through the fog only, and forgets that B misses in clear air too."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = f * qa / (f * qa + (1 - f) * ra)
    return {"fog": fog, "next": fog * qb}
