"""Stops at the valley: the longer run gets lower than that at its end."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    valley = p["B"] / 3 - ((p["B"] / 3) ** 2 - p["C"] / 3) ** 0.5
    return {"shorter": loss(valley), "longer": loss(valley)}
