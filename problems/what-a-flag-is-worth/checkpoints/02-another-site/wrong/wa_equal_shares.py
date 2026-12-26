"""Compares the two rates alone, as if half of the uploads were generated."""


def answer(p):
    h, a = p["hit"], p["mistaken"]
    return {"worth": h / (h + a), "quiet": 1000 * (100 - h) / (200 - h - a)}
