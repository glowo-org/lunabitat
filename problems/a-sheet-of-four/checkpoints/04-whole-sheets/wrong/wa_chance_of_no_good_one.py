"""Takes the chance that a sheet has no good picture."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / (1 - c) ** 4}
