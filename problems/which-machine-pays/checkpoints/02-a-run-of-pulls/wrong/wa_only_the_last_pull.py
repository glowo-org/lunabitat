"""Starts again from one half at every pull, so only the last one counts."""


def answer(p):
    a, b = p["better"], p["worse"]
    x, y = (a, b) if p["run"][-1] else (1 - a, 1 - b)
    return {"good": x / (x + y)}
