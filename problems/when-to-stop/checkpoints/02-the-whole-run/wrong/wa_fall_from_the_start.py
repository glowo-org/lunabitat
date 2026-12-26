"""Types how far the loss has fallen since the start: the constant N is left out, and with it the sign."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    valley = p["B"] / 3 - ((p["B"] / 3) ** 2 - p["C"] / 3) ** 0.5
    return {"shorter": loss(0) - loss(valley), "longer": loss(0) - loss(p["T2"])}
