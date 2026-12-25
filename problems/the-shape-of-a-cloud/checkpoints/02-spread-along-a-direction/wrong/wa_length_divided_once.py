# The vector is divided by its length once and not twice: w^T C w / |w|.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    out = {}
    for name, w in (("var1", p["w1"]), ("var2", p["w2"])):
        out[name] = (a * w[0] * w[0] + 2 * b * w[0] * w[1] + c * w[1] * w[1]) / math.hypot(*w)
    return out
