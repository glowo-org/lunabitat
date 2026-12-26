"""Counts only the top: the shared part gets narrower, and nothing is lost through what the two cover."""


def answer(p):
    c = p["c"][0] / p["c"][1]
    return {"w1": 100 / c}
