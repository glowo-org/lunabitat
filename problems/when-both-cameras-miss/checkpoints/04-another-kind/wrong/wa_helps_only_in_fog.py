"""Lets the heat sensor help in fog only: in clear air it keeps all the misses of A."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    three = f * q**3 + (1 - f) * r**3
    return {"three": 1000 * three, "thermal": 1000 * (f * q * s + (1 - f) * r)}
