"""The slope from the middle to the right neighbour, not between the two neighbours."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (right - middle) / p["s"]
    return {"slope": slope, "dw": -p["fall"] / slope}
