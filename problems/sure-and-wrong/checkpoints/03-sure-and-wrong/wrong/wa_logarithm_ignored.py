"""Differentiates -ln p as if it were -p: the sigmoid's slope alone, with the right sign."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": 2 * (q - y) * q * (1 - q), "lg": (-1 if y else 1) * q * (1 - q)}
