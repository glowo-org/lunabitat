"""Gives the change of the probability for the growth of the score."""

import math


def value(f):
    return f[0] / f[1]


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(odds(p["p0"])),
        "p2": 1 / (1 + 1 / (p["k0"] * odds(p["p0"]))),
        "grow": value(p["goal"]) - value(p["start"]),
    }
