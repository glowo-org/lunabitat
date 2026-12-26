"""Takes the plain mean of fog and clear air, as if half of the pedestrians crossed in fog."""


def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    return {"three": 1000 * (q**3 + r**3) / 2, "thermal": 1000 * (q + r) / 2 * s}
