"""Reads "it flags 5% of the real photos" as "5% of the flags are wrong"."""


def answer(p):
    r, h, a = p["rare"], p["hit"], p["mistaken"]
    return {"flags": r * h + (100 - r) * a, "worth": 1 - a / 100}
