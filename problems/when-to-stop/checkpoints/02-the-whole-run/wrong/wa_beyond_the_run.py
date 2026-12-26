"""Gives the shorter run a loss that comes only after its end."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    return {"shorter": loss(p["T2"]), "longer": loss(p["T2"])}
