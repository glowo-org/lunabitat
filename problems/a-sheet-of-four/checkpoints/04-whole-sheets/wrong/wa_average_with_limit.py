"""Uses the average of the page with the limit, a quarter of the price for each picture."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    average = sum((1 - c) ** n for n in range(p["limit"]))
    return {"cost": price / 4 * average}
