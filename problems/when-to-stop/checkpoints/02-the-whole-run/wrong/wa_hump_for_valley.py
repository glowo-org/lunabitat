"""Takes the wrong one of the two turning points: the highest loss, not the lowest."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    hump = p["B"] / 3 + ((p["B"] / 3) ** 2 - p["C"] / 3) ** 0.5
    return {"shorter": loss(hump), "longer": loss(hump)}
