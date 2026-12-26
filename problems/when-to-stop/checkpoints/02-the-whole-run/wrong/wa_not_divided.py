"""Forgets the division by D, which did not matter for the turning points."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    valley = p["B"] / 3 - ((p["B"] / 3) ** 2 - p["C"] / 3) ** 0.5
    return {"shorter": loss(valley) * p["D"], "longer": loss(p["T2"]) * p["D"]}
