"""Thinks that a curve moves both greys by the same amount, so that their difference stays; the slope is right."""


def answer(p):
    v, T = p["v"], p["T"]
    return {"slope": (T[3] - T[1]) / (v[3] - v[1]), "out": p["d"], "din": p["D"]}
