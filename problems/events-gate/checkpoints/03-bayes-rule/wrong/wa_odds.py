"""Divides the path through the leaked questions by the other path, not by both together."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": a * h / ((1 - a) * c), "leaked_wrong": a * (1 - h) / ((1 - a) * (1 - c))}
