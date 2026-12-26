"""Forgets to divide by 2 at the end of the quadratic formula."""


def answer(p):
    half, product = p["B"] / 3, p["C"] / 3
    root = (half**2 - product) ** 0.5
    return {"valley": 2 * (half - root), "hump": 2 * (half + root)}
