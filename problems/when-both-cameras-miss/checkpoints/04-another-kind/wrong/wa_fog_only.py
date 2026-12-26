"""Takes the cameras and the heat sensor in fog only, and forgets clear air."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    return {"three": 1000 * f * q**3, "thermal": 1000 * f * q * s}
