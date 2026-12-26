"""Takes the plain mean of fog and clear air, as if half of the pedestrians crossed in fog."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    return {"both": 1000 * (qa * qb + ra * rb) / 2, "naive": 1000 * (qa + ra) / 2 * (qb + rb) / 2}
