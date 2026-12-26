"""The lowest loss from 0 to an end is at a turning point in between or at one of the two ends."""


def answer(p):
    loss = lambda t: (p["N"] - p["C"] * t + p["B"] * t**2 - t**3) / p["D"]
    half, product = p["B"] / 3, p["C"] / 3
    root = (half**2 - product) ** 0.5
    lowest = lambda end: min(loss(t) for t in (0, half - root, half + root, end) if t <= end)
    return {"shorter": lowest(p["T1"]), "longer": lowest(p["T2"])}
