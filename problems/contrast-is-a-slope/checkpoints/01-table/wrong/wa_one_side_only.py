"""Takes the middle entry and the next lighter one instead of its two neighbours."""


def answer(p):
    v, T = p["v"], p["T"]
    slope = (T[3] - T[2]) / (v[3] - v[2])
    return {"slope": slope, "out": slope * p["d"], "din": p["D"] / slope}
