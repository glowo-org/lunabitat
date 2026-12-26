"""Looks for the scores where the sigmoid itself has the value s, and where it has 1 - s."""

import math


def answer(p):
    k, s = p["k"], p["s"][0] / p["s"][1]
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    value = math.log(s / (1 - s))
    return {"slope": k / (1 + k) ** 2, "zs": [value, -value]}
