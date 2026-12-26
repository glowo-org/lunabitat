"""Takes the IoU after one whole pixel, 100 (w - 1)/(w + 1), in place of the slope at the start."""


def answer(p):
    c = p["c"][0] / p["c"][1]
    return {"w1": 200 / c - 1}
