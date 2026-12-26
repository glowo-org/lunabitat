"""`tried` is right. One of the two must pay, so B gets what is missing from it to 1."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)
    tried = good * a + (1 - good) * b
    return {"tried": tried, "other": 1 - tried}
