"""Follows the clean questions: the probability that the question has not leaked."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": (1 - a) * c / (a * h + (1 - a) * c), "leaked_wrong": (1 - a) * (1 - c) / (a * (1 - h) + (1 - a) * (1 - c))}
