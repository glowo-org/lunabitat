"""Compares the two scores as if half of the questions had leaked."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": h / (h + c), "leaked_wrong": (1 - h) / (2 - h - c)}
