"""Multiplies by the slope on the way back from the screen to the photo too; the rest is right."""


def answer(p):
    v, T = p["v"], p["T"]
    slope = (T[3] - T[1]) / (v[3] - v[1])
    return {"slope": slope, "out": slope * p["d"], "din": p["D"] * slope}
