"""ln k more in the score taken for k times the probability, also where that is above 1."""

import math


def value(f):
    return f[0] / f[1]


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(odds(p["p0"])),
        "p2": p["k0"] * value(p["p0"]),
        "grow": math.log(odds(p["goal"]) / odds(p["start"])),
    }
