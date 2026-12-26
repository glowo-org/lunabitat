"""Takes the middle entry and the next darker one instead of its two neighbours."""


def answer(p):
    v, T = p["v"], p["T"]
    slope = (T[2] - T[1]) / (v[2] - v[1])
    return {"slope": slope, "out": slope * p["d"], "din": p["D"] / slope}
