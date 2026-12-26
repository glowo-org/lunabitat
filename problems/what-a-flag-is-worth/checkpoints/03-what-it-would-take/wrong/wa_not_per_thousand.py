"""Stops at the number of wrong flags in 10,000 uploads."""


def answer(p):
    return {"need": p["rare"] * p["hit"] * (100 - p["want"]) / p["want"]}
