"""Stops at e^z: the odds themselves for the score, and their ratio for the growth."""


def odds(f):
    return f[0] / (f[1] - f[0])


def answer(p):
    return {
        "z": odds(p["p0"]),
        "p2": 1 / (1 + 1 / (p["k0"] * odds(p["p0"]))),
        "grow": odds(p["goal"]) / odds(p["start"]),
    }
