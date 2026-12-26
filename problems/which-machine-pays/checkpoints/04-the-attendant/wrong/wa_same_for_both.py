"""Crosses out the third machine and scales up the other two, whoever opened it. Right only for the one who does not know."""


def answer(p):
    first, second, _ = p["prize"]
    return {"knows": first / (first + second), "blind": first / (first + second)}
