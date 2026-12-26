"""Gives the probability at ln k: "e^x is its own slope", carried over to the sigmoid."""

import math


def answer(p):
    k, s = p["k"], p["s"][0] / p["s"][1]
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    return {"slope": k / (1 + k), "zs": [-z, z]}
