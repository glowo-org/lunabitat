"""Gives probabilities, not numbers out of 1,000 pedestrians."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    three = f * q**3 + (1 - f) * r**3
    a = f * q + (1 - f) * r
    return {"three": three, "thermal": a * s}
