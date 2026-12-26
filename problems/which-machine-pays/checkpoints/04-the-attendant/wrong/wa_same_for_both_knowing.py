"""The answer for the attendant who knows, twice."""


def answer(p):
    first, second, _ = p["prize"]
    good = first / (first + 2 * second)
    return {"knows": good, "blind": good}
