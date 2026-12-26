"""The change of the loss between the two neighbours, not divided by the change of w."""


def answer(p):
    left, middle, right = p["measured"]
    slope = right - left
    return {"slope": slope, "dw": -p["fall"] / slope}
