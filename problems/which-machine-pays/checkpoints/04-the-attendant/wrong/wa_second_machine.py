"""The probability that the prize is in the second machine, not in the first."""


def answer(p):
    first, second, _ = p["prize"]
    return {"knows": 2 * second / (first + 2 * second), "blind": second / (first + second)}
