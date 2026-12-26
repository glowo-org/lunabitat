"""The value of w after the turn, not the turn."""


def answer(p):
    left, middle, right = p["measured"]
    slope = (right - left) / (2 * p["s"])
    return {"slope": slope, "dw": p["w0"] - p["fall"] / slope}
