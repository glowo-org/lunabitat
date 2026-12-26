"""The change across two steps of the table, divided by the length of one: twice the slope."""


def answer(p):
    v, T = p["v"], p["T"]
    slope = (T[3] - T[1]) / (v[3] - v[2])
    return {"slope": slope, "out": slope * p["d"], "din": p["D"] / slope}
