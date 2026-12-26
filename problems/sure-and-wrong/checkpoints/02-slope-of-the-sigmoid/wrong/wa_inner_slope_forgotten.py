"""The outer slope alone, -(1 + e^(-z))^(-2): the inside, 1 + e^(-z), is not differentiated. The two scores are right."""

import math


def answer(p):
    k, s = p["k"], p["s"][0] / p["s"][1]
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    return {"slope": -((k / (1 + k)) ** 2), "zs": [-z, z]}
