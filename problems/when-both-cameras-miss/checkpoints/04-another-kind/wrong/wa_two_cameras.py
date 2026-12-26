"""Counts the two new cameras and forgets the first one."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    a = f * q + (1 - f) * r
    return {"three": 1000 * (f * q**2 + (1 - f) * r**2), "thermal": 1000 * a * s}
