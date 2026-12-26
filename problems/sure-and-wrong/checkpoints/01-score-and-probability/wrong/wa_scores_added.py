"""Adds the two scores in place of subtracting them: the logarithm of the product of the odds."""

import math


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(odds(p["p0"])),
        "p2": 1 / (1 + 1 / (p["k0"] * odds(p["p0"]))),
        "grow": math.log(odds(p["goal"]) * odds(p["start"])),
    }
