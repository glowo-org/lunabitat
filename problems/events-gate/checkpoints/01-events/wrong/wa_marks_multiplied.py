"""Multiplies the shares without each mark, as if a leak told nothing about hard and easy."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": (1 - a) * (1 - b), "some": 1 - (1 - a) * (1 - m)}
