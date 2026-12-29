"""The average without a limit."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": 1 / c}
