"""Stops at the product along the path: generated and flagged, as a share of all uploads, not of the flagged ones."""


def answer(p):
    right, wrong = p["rare"] * p["hit"], (100 - p["rare"]) * p["mistaken"]
    return {"flags": right + wrong, "worth": right / 10000}
