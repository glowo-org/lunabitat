"""After a question that has not leaked, takes the rate of those that have."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    u, m = p["after_leaked"] / 100, p["after_clean"] / 100
    return {"neither": 1 - (a + b - c), "some": 1 - (1 - a) * (1 - u)}
