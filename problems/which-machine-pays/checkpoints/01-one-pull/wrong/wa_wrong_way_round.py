"""Answers how likely a win is on the better machine, not how likely the better machine is after a win."""


def answer(p):
    a, b = p["better"], p["worse"]
    return {"good": a, "again": a * a + (1 - a) * b}
