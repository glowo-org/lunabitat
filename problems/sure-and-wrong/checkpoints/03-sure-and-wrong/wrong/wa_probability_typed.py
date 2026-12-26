"""Types the probability for both slopes. Without a bird it is the log-loss's slope, and the square's catches it."""


def answer(p):
    y = 1 if p["truth"] == "bird" else 0
    q = (1 / (p["sure"] + 1)) if y else p["sure"] / (p["sure"] + 1)
    return {"sq": q, "lg": q}
