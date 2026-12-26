"""The change in the photo over the change on the screen: the slope upside down."""


def answer(p):
    v, T = p["v"], p["T"]
    slope = (v[3] - v[1]) / (T[3] - T[1])
    return {"slope": slope, "out": slope * p["d"], "din": p["D"] / slope}
