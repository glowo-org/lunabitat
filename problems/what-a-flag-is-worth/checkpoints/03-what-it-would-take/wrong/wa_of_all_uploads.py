"""Divides the wrong flags by all 10,000 uploads, not by the real photos among them."""


def answer(p):
    return {"need": 1000 * p["rare"] * p["hit"] * (100 - p["want"]) / p["want"] / 10000}
