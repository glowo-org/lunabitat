"""The price of one sheet."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price}
