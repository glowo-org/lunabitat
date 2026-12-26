"""Uses the losses of the other label: the network would be right."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": 2 * (q - 1 + y) * q * (1 - q), "lg": q - 1 + y}
