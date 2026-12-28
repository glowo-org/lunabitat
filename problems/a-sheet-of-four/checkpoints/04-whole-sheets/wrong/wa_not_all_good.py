"""Takes 1 minus the chance that all four are good."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / (1 - c**4)}
