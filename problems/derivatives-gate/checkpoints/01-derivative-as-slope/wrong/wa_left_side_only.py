"""The slope from the left neighbour to the middle, not between the two neighbours."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (middle - left) / p["s"]
    return {"slope": slope, "dw": -p["fall"] / slope}
