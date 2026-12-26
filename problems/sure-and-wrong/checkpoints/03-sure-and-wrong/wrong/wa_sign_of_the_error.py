"""Loses the -1 inside (1 - p)^2 and the one before ln p: both slopes with the other sign."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": -2 * (q - y) * q * (1 - q), "lg": y - q}
