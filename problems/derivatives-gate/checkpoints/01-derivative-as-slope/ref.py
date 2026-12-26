"""The change of the loss from one neighbour to the other, for each 1 of w; and the turn that is worth -fall."""


def answer(p):
    left, _, right = p["measured"]
    slope = (right - left) / (2 * p["s"])
    return {"slope": slope, "dw": -p["fall"] / slope}
