"""Counts good pictures, as if the shop always went on to the limit."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": limit * c}
