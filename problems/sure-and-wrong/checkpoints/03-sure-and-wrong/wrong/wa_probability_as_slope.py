"""Takes p for the slope of the sigmoid ("e^x is its own slope"), in both chains."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": 2 * (q - y) * q, "lg": -1 if y else q / (1 - q)}
