"""Starts from the answer of checkpoint 1, which has the first win in it, and then counts all pulls of the run."""


def answer(p):
    a, b = p["better"], p["worse"]
    x, y = a, b
    for paid in p["run"]:
        x, y = (x * a, y * b) if paid else (x * (1 - a), y * (1 - b))
    return {"good": x / (x + y)}
