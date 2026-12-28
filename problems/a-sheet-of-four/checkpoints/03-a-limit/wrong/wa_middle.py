"""The plain mean of the possible numbers, as if all were equally likely."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": (limit + 1) / 2}
