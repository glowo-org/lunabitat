"""Reads the table as if B had missed the pedestrian, and asks about A."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    b = f * qb + (1 - f) * rb
    return {"fog": f * qb / b, "next": (f * qa * qb + (1 - f) * ra * rb) / b}
