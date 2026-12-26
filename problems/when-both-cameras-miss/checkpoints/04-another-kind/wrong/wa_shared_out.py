"""Divides the misses of A by the number of devices."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    a = f * q + (1 - f) * r
    return {"three": 1000 * a / 3, "thermal": 1000 * a / 2}
