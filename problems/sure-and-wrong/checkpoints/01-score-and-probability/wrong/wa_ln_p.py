"""Takes ln p for the score: "ln undoes e^x", used on p itself, or ln(1/p - 1) split into ln(1/p) - ln 1.
The growth is then ln q - ln p. The probability after the step is right."""

import math


def value(f):
    return f[0] / f[1]


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": math.log(value(p["p0"])),
        "p2": 1 / (1 + 1 / (p["k0"] * odds(p["p0"]))),
        "grow": math.log(value(p["goal"]) / value(p["start"])),
    }
