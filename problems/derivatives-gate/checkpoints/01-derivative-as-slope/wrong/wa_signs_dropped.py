"""Both sizes are right, but the signs are gone."""


def answer(p):
    left, middle, right = p["measured"]
    slope = abs(right - left) / (2 * p["s"])
    return {"slope": slope, "dw": p["fall"] / slope}
