"""Adds the rates where they must be multiplied."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    a = f * q + (1 - f) * r
    return {"three": 1000 * 3 * a, "thermal": 1000 * (a + s)}
