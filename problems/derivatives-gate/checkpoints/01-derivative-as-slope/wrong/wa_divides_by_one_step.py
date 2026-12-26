"""The change between the two neighbours, divided by one step of w instead of two."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (right - left) / p["s"]
    return {"slope": slope, "dw": -p["fall"] / slope}
