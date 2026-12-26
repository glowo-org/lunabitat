"""The slope of the log-loss in p, -1/p (without a bird 1/(1 - p)), not in z."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": 2 * (q - y) * q * (1 - q), "lg": -1 / q if y else 1 / (1 - q)}
