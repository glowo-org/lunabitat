"""Starts from one half, but counts only the pulls after the first one."""


def answer(p):
    a, b = p["better"], p["worse"]
    x = y = 0.5
    for paid in p["run"][1:]:
        x, y = (x * a, y * b) if paid else (x * (1 - a), y * (1 - b))
    return {"good": x / (x + y)}
