"""The number of sheets, not what they cost."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": 1 / (1 - (1 - c) ** 4)}
