"""Puts the share of the weather into every factor, and not once into each product."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    return {"three": 1000 * ((f * q) ** 3 + ((1 - f) * r) ** 3), "thermal": 1000 * (f * q * f * s + (1 - f) * r * (1 - f) * s)}
