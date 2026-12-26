"""Divides the greys themselves, screen by photo: how much lighter the grey becomes, not how a difference changes."""


def answer(p):
    gain = p["T"][2] / p["v"][2]
    return {"slope": gain, "out": gain * p["d"], "din": p["D"] / gain}
