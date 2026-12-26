"""Goes on with the scores of model A, found one checkpoint before."""


def answer(p):
    a = p["leaked"] / p["n"]
    h, c = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    return {"leaked_right": a * h / (a * h + (1 - a) * c), "leaked_wrong": a * (1 - h) / (a * (1 - h) + (1 - a) * (1 - c))}
