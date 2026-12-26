"""Gives how often B is right, or wrong, when the question has leaked: the other direction."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": h, "leaked_wrong": 1 - h}
