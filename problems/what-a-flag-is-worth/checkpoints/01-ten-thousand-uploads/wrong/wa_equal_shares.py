"""Compares the two rates as if half of the uploads were generated."""


def answer(p):
    h, a = p["hit"], p["mistaken"]
    return {"flags": 50 * h + 50 * a, "worth": h / (h + a)}
