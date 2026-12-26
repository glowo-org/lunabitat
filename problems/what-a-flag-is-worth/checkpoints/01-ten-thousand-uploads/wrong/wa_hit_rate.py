"""The classic: gives the share of generated pictures that are flagged for the share of flagged ones that are generated."""


def answer(p):
    r, h, a = p["rare"], p["hit"], p["mistaken"]
    return {"flags": r * h + (100 - r) * a, "worth": h / 100}
