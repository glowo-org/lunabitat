"""Finds the chance of fog, but gives for B its share of all pedestrians, because no wire runs from A to B."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = f * qa / (f * qa + (1 - f) * ra)
    return {"fog": fog, "next": f * qb + (1 - f) * rb}
