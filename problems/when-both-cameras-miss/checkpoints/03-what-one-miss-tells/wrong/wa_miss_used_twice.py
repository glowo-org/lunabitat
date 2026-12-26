"""Finds the chance of fog after the miss of A, and then counts this miss once more on both paths to B."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = f * qa / (f * qa + (1 - f) * ra)
    return {"fog": fog, "next": fog * qa * qb + (1 - fog) * ra * rb}
