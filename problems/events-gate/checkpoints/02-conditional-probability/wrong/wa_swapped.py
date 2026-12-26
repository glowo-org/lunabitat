"""Types the two scores the wrong way round."""


def answer(p):
    a, r, j = (p[k] / p["n"] for k in ("leaked", "right", "right_leaked"))
    return {"on_leaked": (r - j) / (1 - a), "clean": j / a}
