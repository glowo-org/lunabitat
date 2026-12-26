"""Takes the questions that are both for a third group, beside the leaked ones and the hard ones."""


def answer(p):
    a, b, c = (p[k] / p["n"] for k in ("leaked", "hard", "hard_leaked"))
    m = p["after_clean"] / 100
    return {"neither": 1 - a - b - c, "some": 1 - (1 - a) * (1 - m)}
