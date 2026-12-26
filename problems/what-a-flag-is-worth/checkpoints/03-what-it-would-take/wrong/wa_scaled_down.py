"""Cuts the old rate in the ratio of the two worths, as if a flag were worth twice as much with half the mistakes."""


def answer(p):
    r, h, a = p["rare"], p["hit"], p["mistaken"]
    worth = r * h / (r * h + (100 - r) * a)
    return {"need": 10 * a * worth / (p["want"] / 100)}
