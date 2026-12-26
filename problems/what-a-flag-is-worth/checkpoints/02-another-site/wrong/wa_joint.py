"""Stops at the products: shares of all uploads, not of the flagged ones or of those without a flag."""


def answer(p):
    s, h = p["common"], p["hit"]
    return {"worth": s * h / 10000, "quiet": s * (100 - h) / 10}
