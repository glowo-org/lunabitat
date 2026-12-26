"""Compares the two rates of A as if fog and clear air were equally common."""


def answer(p):
    f, qa, ra, qb, rb = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "b_fog", "b_clear"))
    fog = qa / (qa + ra)
    return {"fog": fog, "next": fog * qb + (1 - fog) * rb}
