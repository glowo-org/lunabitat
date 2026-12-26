"""The change of w over the change of the loss: the slope upside down."""


def answer(p):
    left, middle, right = p["measured"]
    slope = 2 * p["s"] / (right - left)
    return {"slope": slope, "dw": -p["fall"] / slope}
