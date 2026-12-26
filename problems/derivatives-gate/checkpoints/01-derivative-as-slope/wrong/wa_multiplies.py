"""The fall is multiplied by the slope, not divided by it."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (right - left) / (2 * p["s"])
    return {"slope": slope, "dw": -p["fall"] * slope}
