"""Takes all generated pictures as flagged, and forgets that the filter misses some."""


def answer(p):
    wrong = 100 * p["rare"] * (100 - p["want"]) / p["want"]
    return {"need": 1000 * wrong / (100 * (100 - p["rare"]))}
