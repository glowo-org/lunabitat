"""Finds both moments of slope 0, and takes the highest one for the lowest one."""


def answer(p):
    half, product = p["B"] / 3, p["C"] / 3
    root = (half**2 - product) ** 0.5
    return {"valley": half + root, "hump": half - root}
