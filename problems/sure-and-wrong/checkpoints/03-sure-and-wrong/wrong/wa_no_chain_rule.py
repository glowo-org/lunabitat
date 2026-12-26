"""The slope of the squared error in p, not in z: the slope of the sigmoid is left out. The other is right."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": 2 * (q - y), "lg": q - y}
