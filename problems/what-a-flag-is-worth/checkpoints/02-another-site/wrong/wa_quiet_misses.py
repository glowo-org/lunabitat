"""Right for the flags, but takes the share of generated pictures that slip through for the share among those without a flag."""


def answer(p):
    s, h, a = p["common"], p["hit"], p["mistaken"]
    return {"worth": s * h / (s * h + (100 - s) * a), "quiet": 10 * (100 - h)}
