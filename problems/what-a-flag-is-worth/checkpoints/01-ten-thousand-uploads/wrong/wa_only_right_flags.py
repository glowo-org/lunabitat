"""Counts the flags on generated pictures only, and forgets that real photos get flags too: then every flag is right."""


def answer(p):
    return {"flags": p["rare"] * p["hit"], "worth": 1}
