"""Divides the right flags by the wrong ones, not by all flags."""


def answer(p):
    right, wrong = p["rare"] * p["hit"], (100 - p["rare"]) * p["mistaken"]
    return {"flags": right + wrong, "worth": right / wrong}
