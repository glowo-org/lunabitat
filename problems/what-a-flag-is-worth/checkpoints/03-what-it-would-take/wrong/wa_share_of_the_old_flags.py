"""Keeps the number of flags that the old filter gave, and lets the share left by `want` of them be wrong."""


def answer(p):
    flags = p["rare"] * p["hit"] + (100 - p["rare"]) * p["mistaken"]
    return {"need": 1000 * flags * (100 - p["want"]) / 100 / (100 * (100 - p["rare"]))}
