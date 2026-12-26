import math


def odds(f):
    return f[0] / (f[1] - f[0])  # p / (1 - p) for the fraction p = f[0] / f[1]


def answer(p):
    z = math.log(odds(p["p0"]))  # e^z is p / (1 - p)
    after = p["k0"] * odds(p["p0"])  # ln k more in the score: k times the odds
    return {"z": z, "p2": after / (1 + after), "grow": math.log(odds(p["goal"]) / odds(p["start"]))}
