"""The classic: multiplies what a camera misses of all pedestrians three times, as if the weather did not matter."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    a = f * q + (1 - f) * r
    return {"three": 1000 * a**3, "thermal": 1000 * a * s}
