"""Gives the follow-up the chance of the question: two draws from the same share."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": 1 - (1 - a) ** 2}
