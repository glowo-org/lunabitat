"""Divides the path of the better machine by the other path, not by the sum of both."""


def answer(p):
    a, b = p["better"], p["worse"]
    return {"good": a / b, "again": a / b * a}
