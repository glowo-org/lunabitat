"""The misses are independent in each weather, so it takes them for independent over all pedestrians: the same number twice."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    both = f * qa * qb + (1 - f) * ra * rb
    return {"both": 1000 * both, "naive": 1000 * both}
