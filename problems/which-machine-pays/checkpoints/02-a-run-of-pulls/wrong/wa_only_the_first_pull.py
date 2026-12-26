"""Stays with the answer of checkpoint 1."""


def answer(p):
    return {"good": p["better"] / (p["better"] + p["worse"])}
