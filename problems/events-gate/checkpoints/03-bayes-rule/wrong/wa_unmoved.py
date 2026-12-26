"""Lets the answer of B tell nothing about the question."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": a, "leaked_wrong": a}
