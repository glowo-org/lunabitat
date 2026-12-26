"""Lets `want` percent of the flags be wrong, not right."""


def answer(p):
    wrong = p["rare"] * p["hit"] * p["want"] / (100 - p["want"])
    return {"need": 1000 * wrong / (100 * (100 - p["rare"]))}
