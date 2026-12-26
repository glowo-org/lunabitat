"""Puts ln k alone into the sigmoid: the score after the step without the score before it."""

import math


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(odds(p["p0"])),
        "p2": p["k0"] / (1 + p["k0"]),
        "grow": math.log(odds(p["goal"]) / odds(p["start"])),
    }
