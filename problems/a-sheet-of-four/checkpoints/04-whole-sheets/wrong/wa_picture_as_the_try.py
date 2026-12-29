"""Takes the chance of one picture for the chance of a sheet."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / c}
