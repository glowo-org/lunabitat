"""Finds the right epochs, but types the losses there."""


def answer(p):
    half, product = p["B"] / 3, p["C"] / 3
    root = (half**2 - product) ** 0.5
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    return {"valley": loss(half - root), "hump": loss(half + root)}
