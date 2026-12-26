"""Stops at the path, and does not divide by all the right, or wrong, answers."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": a * h, "leaked_wrong": a * (1 - h)}
