"""Carries the numbers of the first site over, as if they belonged to the filter alone."""


def answer(p):
    r, h, a = p["rare"], p["hit"], p["mistaken"]
    missed, passed = r * (100 - h), (100 - r) * (100 - a)
    return {"worth": r * h / (r * h + (100 - r) * a), "quiet": 1000 * missed / (missed + passed)}
