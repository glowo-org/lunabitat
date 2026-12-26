"""Gives the share of the flagged pictures that are real."""


def answer(p):
    right, wrong = p["rare"] * p["hit"], (100 - p["rare"]) * p["mistaken"]
    return {"flags": right + wrong, "worth": wrong / (right + wrong)}
