"""Differentiates once too often: finds the epoch at which the slope itself is largest, not the one where it is 0."""


def answer(p):
    return {"valley": p["B"] / 3, "hump": p["B"] / 3}
