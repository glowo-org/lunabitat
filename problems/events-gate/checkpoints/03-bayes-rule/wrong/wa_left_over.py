"""Takes the leaks after a wrong answer for what the leaks after a right one leave over."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    return {"leaked_right": a * h / (a * h + (1 - a) * c), "leaked_wrong": 1 - a * h / (a * h + (1 - a) * c)}
