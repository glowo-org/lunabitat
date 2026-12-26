"""Lets the score grow by k, not by ln k."""

import math


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(odds(p["p0"])),
        "p2": 1 / (1 + math.exp(-math.log(odds(p["p0"])) - p["k0"])),
        "grow": math.log(odds(p["goal"]) / odds(p["start"])),
    }
