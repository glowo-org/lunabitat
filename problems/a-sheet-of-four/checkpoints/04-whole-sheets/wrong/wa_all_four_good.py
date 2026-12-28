"""Waits for a sheet on which all four pictures are good."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / c**4}
