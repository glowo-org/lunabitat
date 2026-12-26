"""Solves p (1 - p) = s and gives the two probabilities, not their scores."""

import math


def answer(p):
    k, s = p["k"], p["s"][0] / p["s"][1]
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    return {"slope": k / (1 + k) ** 2, "zs": [1 / 2 - root, 1 / 2 + root]}
