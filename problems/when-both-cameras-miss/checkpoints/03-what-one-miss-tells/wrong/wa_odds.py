"""Divides the path through the fog by the path through clear air, not by both together."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = f * qa / (f * qa + (1 - f) * ra)
    return {"fog": f * qa / ((1 - f) * ra), "next": fog * qb + (1 - fog) * rb}
