"""Goes on counting pictures, a quarter of the price each: as if the shop could stop in the middle of a sheet."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / 4 / c}
