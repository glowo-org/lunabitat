"""Counts the fog and forgets that the cameras miss pedestrians in clear air too."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    return {"both": 1000 * f * qa * qb, "naive": 1000 * (f * qa) * (f * qb)}
