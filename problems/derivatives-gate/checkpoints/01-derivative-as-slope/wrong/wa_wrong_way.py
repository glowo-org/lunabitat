"""The minus sign of the fall is forgotten: with this turn the loss climbs by that much."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (right - left) / (2 * p["s"])
    return {"slope": slope, "dw": p["fall"] / slope}
