"""For "no leak", multiplies what is left of all three shares, also of the rate after a leak."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    u, m = p["after_leaked"] / 100, p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": 1 - (1 - a) * (1 - u) * (1 - m)}
