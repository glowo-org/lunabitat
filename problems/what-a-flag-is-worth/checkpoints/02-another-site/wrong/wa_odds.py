"""Divides one path by the other, not by the two together."""


def answer(p):
    s, h, a = p["common"], p["hit"], p["mistaken"]
    return {"worth": s * h / ((100 - s) * a), "quiet": 1000 * s * (100 - h) / ((100 - s) * (100 - a))}
