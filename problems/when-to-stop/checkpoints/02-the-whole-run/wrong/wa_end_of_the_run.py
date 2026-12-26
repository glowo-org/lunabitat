"""Takes the loss at the end of each run. The shorter run was better in its valley."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    return {"shorter": loss(p["T1"]), "longer": loss(p["T2"])}
