def answer(p):
    f, q, r, s = (p[k] / 100 for k in ("fog", "a_fog", "a_clear", "heat"))
    three = f * q**3 + (1 - f) * r**3
    a = f * q + (1 - f) * r                    # the sensor misses the same share in both weathers
    return {"three": 1000 * three, "thermal": 1000 * a * s}
