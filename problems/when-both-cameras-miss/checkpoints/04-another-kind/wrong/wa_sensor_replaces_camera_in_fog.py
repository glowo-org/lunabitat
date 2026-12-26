"""Lets the heat sensor watch in fog and the camera in clear air, as if only one device worked at a time."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    three = f * q**3 + (1 - f) * r**3
    return {"three": 1000 * three, "thermal": 1000 * (f * s + (1 - f) * r)}
