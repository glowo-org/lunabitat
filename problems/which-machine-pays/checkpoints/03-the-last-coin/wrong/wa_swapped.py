"""Both numbers are right, but each stands for the other machine."""


def answer(p):
    a, b, wins = p["better"], p["worse"], sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a) ** losses, b**wins * (1 - b) ** losses
    good = x / (x + y)
    return {"tried": (1 - good) * a + good * b, "other": good * a + (1 - good) * b}
