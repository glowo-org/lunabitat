"""Loses the minus of e^(-z) on the way back: ln((1 - p)/p). The other two are right."""

import math


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": -math.log(odds(p["p0"])),
        "p2": 1 / (1 + 1 / (p["k0"] * odds(p["p0"]))),
        "grow": -math.log(odds(p["goal"]) / odds(p["start"])),
    }
