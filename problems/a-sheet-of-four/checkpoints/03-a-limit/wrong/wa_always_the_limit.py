"""Every customer gets as many pictures as the limit allows."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": limit}
