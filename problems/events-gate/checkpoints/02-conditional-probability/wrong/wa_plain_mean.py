"""Takes the score on the whole test for the plain mean of the two scores."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": j / a, "clean": 2 * r - j / a}
