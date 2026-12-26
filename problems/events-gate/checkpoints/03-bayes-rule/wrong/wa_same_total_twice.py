"""Divides by the right answers of B both times, also after a wrong answer."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    right = a * h + (1 - a) * c
    return {"leaked_right": a * h / right, "leaked_wrong": a * (1 - h) / right}
