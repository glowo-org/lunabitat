"""Gives the term C t the slope 0, as if it were a constant: 2 B t = 3 t^2."""


def answer(p):
    return {"valley": 0, "hump": 2 * p["B"] / 3}
