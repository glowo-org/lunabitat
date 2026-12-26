"""Reads "not leaked and not hard" as "not both"."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - c, "some": 1 - (1 - a) * (1 - m)}
