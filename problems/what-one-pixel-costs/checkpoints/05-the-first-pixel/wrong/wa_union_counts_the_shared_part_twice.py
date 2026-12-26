"""Takes the two areas together, 2wh, for what the boxes cover: 100 (w - x)/(2w), with the slope -50/w."""


def answer(p):
    c = p["c"][0] / p["c"][1]
    return {"w1": 50 / c}
