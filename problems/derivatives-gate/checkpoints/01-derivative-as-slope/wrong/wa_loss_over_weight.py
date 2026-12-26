"""The loss divided by the weight, not their changes."""


def answer(p):
    left, middle, right = p["measured"]
    slope = middle / p["w0"]
    return {"slope": slope, "dw": -p["fall"] / slope}
