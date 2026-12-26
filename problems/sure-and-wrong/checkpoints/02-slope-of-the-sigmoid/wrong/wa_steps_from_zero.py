"""The average slope from the score 0 to ln k, in place of the slope at ln k."""

import math


def answer(p):
    k, s = p["k"], p["s"][0] / p["s"][1]
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    return {"slope": (k / (1 + k) - 1 / 2) / math.log(k), "zs": [-z, z]}
