"""Forgets the 2 of the square."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": (q - y) * q * (1 - q), "lg": q - y}
